import fitz  # PyMuPDF
import re
from typing import List, Dict, Any, Optional
from backend.preprocessing.normalize import normalize_text
from backend.preprocessing.entity_detector import detect_entities
from backend.preprocessing.entity_preserver import EntityPreserver
from backend.preprocessing.remove_headers import remove_headers_footers
from backend.preprocessing.remove_page_numbers import remove_page_numbers
from backend.preprocessing.ocr_cleanup import cleanup_ocr_noise
from backend.preprocessing.merge_lines import merge_broken_lines
from backend.preprocessing.paragraph_rebuilder import rebuild_paragraphs
from backend.preprocessing.semantic_chunker import chunk_document
from backend.preprocessing.timeline_detector import detect_timeline_signals, normalize_date_string
from backend.preprocessing.procedural_parser import detect_procedural_events
from backend.preprocessing.validators import validate_preprocessed_output
from backend.schemas.response import MasterPreprocessingResponse

def extract_text_from_pdf(file_path: Optional[str] = None, file_bytes: Optional[bytes] = None) -> List[str]:
    """Stage 1: PDF Extraction via PyMuPDF"""
    pages = []
    if file_path:
        doc = fitz.open(file_path)
        for page in doc:
            pages.append(page.get_text())
    elif file_bytes:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        for page in doc:
            pages.append(page.get_text())
    return pages

def split_raw_text_to_pages(raw_text: str) -> List[str]:
    """Helper to split raw text payload to pages on a best-effort basis"""
    if not raw_text:
        return []
    if '\x0c' in raw_text:
        return [p.strip() for p in raw_text.split('\x0c')]
    
    # Split by common page headers or markers
    page_indicators = re.split(r'\n+(?=Page\s+\d+|- \d+ -|\[\d+\])', raw_text)
    if len(page_indicators) > 1:
        return [p.strip() for p in page_indicators]
    return [raw_text]

def clean_whitespace(text: str) -> str:
    """Stage 5: Whitespace Cleanup"""
    if not text:
        return ""
    lines = []
    for line in text.split('\n'):
        cleaned = re.sub(r'[ \t]+', ' ', line).strip()
        lines.append(cleaned)
    return '\n'.join(lines)

def build_relationships(chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Build the relationship graph mapping semantic connections between chunks"""
    relationships = []
    
    # 1. Semantic Adjacency (Sequential reading flow)
    for i in range(len(chunks) - 1):
        relationships.append({
            "source": chunks[i]["chunk_id"],
            "target": chunks[i+1]["chunk_id"],
            "relationship_type": "semantic_adjacency"
        })
        
    # 2. Parent-Child (Section hierarchy)
    section_first_chunks = {}
    for chunk in chunks:
        sec = chunk["parent_section"]
        if sec not in section_first_chunks:
            section_first_chunks[sec] = chunk["chunk_id"]
        else:
            relationships.append({
                "source": section_first_chunks[sec],
                "target": chunk["chunk_id"],
                "relationship_type": "parent_child"
            })
            
    # 3. Entity Continuity (Chains of same entities)
    entity_to_chunks = {}
    for chunk in chunks:
        for ent in chunk["entities"]:
            if ent not in entity_to_chunks:
                entity_to_chunks[ent] = []
            entity_to_chunks[ent].append(chunk["chunk_id"])
            
    for ent, chunk_ids in entity_to_chunks.items():
        for k in range(len(chunk_ids) - 1):
            relationships.append({
                "source": chunk_ids[k],
                "target": chunk_ids[k+1],
                "relationship_type": "entity_continuity"
            })
            
    # 4. Chronology (Sequential timeline)
    chunk_dates = []
    for chunk in chunks:
        for date_str in chunk["timeline_signals"]:
            chunk_dates.append((chunk["chunk_id"], date_str))
            
    def parse_to_date_key(d_str):
        match = re.search(r'\b\d{4}\b', d_str)
        year = int(match.group(0)) if match else 9999
        months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
        month_idx = 1
        for idx, m in enumerate(months):
            if m in d_str.lower():
                month_idx = idx + 1
                break
        day_match = re.search(r'\b\d{1,2}\b', d_str)
        day = int(day_match.group(0)) if day_match else 1
        return (year, month_idx, day)
        
    sorted_chunk_dates = sorted(chunk_dates, key=lambda x: parse_to_date_key(x[1]))
    for k in range(len(sorted_chunk_dates) - 1):
        relationships.append({
            "source": sorted_chunk_dates[k][0],
            "target": sorted_chunk_dates[k+1][0],
            "relationship_type": "chronology"
        })
        
    return relationships

async def preprocess_document(
    document_id: str,
    file_path: Optional[str] = None,
    raw_text_payload: Optional[str] = None,
    file_bytes: Optional[bytes] = None
) -> MasterPreprocessingResponse:
    """
    Coordinates the 15-stage preprocessing pipeline.
    """
    # Stage 1: Extraction
    if file_path or file_bytes:
        pages_text = extract_text_from_pdf(file_path=file_path, file_bytes=file_bytes)
    elif raw_text_payload:
        pages_text = split_raw_text_to_pages(raw_text_payload)
    else:
        raise ValueError("Must provide either a file path, file bytes, or raw text payload.")
        
    if not pages_text:
        pages_text = [""]

    # Stage 2: Unicode Normalization
    normalized_pages = [normalize_text(page) for page in pages_text]
    
    # Stage 3: Entity Detection
    global_entities = detect_entities(normalized_pages)
    
    # Stage 4: Preservation Mapping
    preserver = EntityPreserver(global_entities)
    masked_pages = [preserver.mask_entities(page) for page in normalized_pages]
    
    # Stage 5: Whitespace Cleanup
    whitespace_pages = [clean_whitespace(page) for page in masked_pages]
    
    # Stage 6: Header/Footer Removal
    no_headers_pages = remove_headers_footers(whitespace_pages)
    
    # Stage 7: Page Number Removal
    no_page_nums_pages = remove_page_numbers(no_headers_pages)
    
    # Stage 8: OCR Cleanup
    ocr_cleaned_pages = cleanup_ocr_noise(no_page_nums_pages)
    
    # Stage 9: Broken Line Merging
    merged_lines_pages = merge_broken_lines(ocr_cleaned_pages)
    
    # Stage 10: Paragraph Rebuilder
    rebuilt_pages = rebuild_paragraphs(merged_lines_pages)
    
    # Unmask the protected entities after restructuring/formatting cleanups
    unmasked_pages = [preserver.unmask_entities(page) for page in rebuilt_pages]
    
    # Stage 14: Semantic Chunking (incorporates Stage 11 Section Detection)
    chunks = chunk_document(unmasked_pages, global_entities)
    
    # Stage 12 & 13: Timeline & Procedural Signals mapping
    global_timeline_list = []
    seen_timeline = set()
    
    for chunk in chunks:
        signals = detect_timeline_signals(chunk["text"], chunk["page_index"])
        for sig in signals:
            key = (sig["date_str"], sig["page_index"], sig["description"])
            if key not in seen_timeline:
                seen_timeline.add(key)
                global_timeline_list.append(sig)
                
        proc_events = detect_procedural_events(chunk["text"], chunk["page_index"])
        for pe in proc_events:
            date_str = "Procedural Milestone"
            if signals:
                date_str = signals[0]["date_str"]
                
            key = (pe["event_name"], pe["page_index"], pe["snippet"])
            if key not in seen_timeline:
                seen_timeline.add(key)
                global_timeline_list.append({
                    "date_str": date_str,
                    "normalized_date": normalize_date_string(date_str) if date_str != "Procedural Milestone" else None,
                    "event_type": "procedural",
                    "description": f"{pe['event_name']}: {pe['snippet']}",
                    "page_index": pe["page_index"]
                })
                
    # Build relationship graph
    relationships = build_relationships(chunks)
    
    # Formulate payload
    response_payload = {
        "document_id": document_id,
        "global_entities": global_entities,
        "global_timeline": global_timeline_list,
        "chunks": chunks,
        "relationships": relationships,
        "summary": f"Processed {len(pages_text)} pages, extracted {len(global_entities)} entities, {len(global_timeline_list)} timeline signals, {len(chunks)} chunks, and established {len(relationships)} relationships."
    }
    
    # Stage 15: Schema validation wrapper
    return validate_preprocessed_output(response_payload)
