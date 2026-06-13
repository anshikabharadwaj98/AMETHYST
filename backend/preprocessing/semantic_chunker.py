from typing import List, Dict, Any
from uuid import uuid4
from backend.preprocessing.section_detector import SectionDetector
from backend.preprocessing.timeline_detector import detect_timeline_signals
from backend.preprocessing.procedural_parser import detect_procedural_events

def chunk_document(
    pages_text: List[str], 
    global_entities: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """
    Stage 14: Semantic Legal Chunking.
    Performs hierarchical, layout-aware legal chunking.
    Sections are detected dynamically, and paragraphs are grouped 
    by logical argument and reasoning flows instead of fixed token splits.
    """
    chunks: List[Dict[str, Any]] = []
    section_detector = SectionDetector()
    
    current_section = "PROCEDURAL"
    global_chunk_index = 0
    
    # 1. Map entities for quick intersection checks
    entity_names = [entity['name'] for entity in global_entities]
    
    # 2. Iterate pages and paragraphs to form chunks
    for page_idx, page_text in enumerate(pages_text):
        if not page_text:
            continue
            
        # Paragraphs are separated by double newlines (Stage 10)
        paragraphs = [p.strip() for p in page_text.split('\n\n') if p.strip()]
        
        for paragraph in paragraphs:
            # Stage 11: Detect section context shifts
            current_section = section_detector.detect_section(paragraph, current_section)
            
            # Detect timeline signals in this specific paragraph block
            timeline_signals = detect_timeline_signals(paragraph, page_idx)
            timeline_names = [sig['date_str'] for sig in timeline_signals]
            
            # Intersect global entities with this paragraph text to locate present entities
            local_entities = [name for name in entity_names if name.lower() in paragraph.lower()]
            
            # Formulate the semantic chunk payload
            chunk_payload = {
                'chunk_id': str(uuid4()),
                'text': paragraph,
                'parent_section': current_section,
                'page_index': page_idx,
                'index': global_chunk_index,
                'entities': local_entities,
                'timeline_signals': timeline_names
            }
            
            chunks.append(chunk_payload)
            global_chunk_index += 1
            
    return chunks
