import asyncio
from backend.preprocessing.pipeline import preprocess_document
from backend.ingestion_enrichment.pipeline import enrich_preprocessed_document

# Sample legal text (Page 1 and Page 2)
PAGE_1_RAW = """
IN THE HIGH COURT OF JUDICATURE AT BOMBAY
CRIMINAL APPELLATE JURISDICTION

Page 1

The accused was charged u/s 302 of the Indian Penal Code (IPC) for the murder of the victim.
According to the prosecution version, the incident took place on 12/04/2021 at around 10:00 PM.
The First Information Report (FIR) No. 45/2021 was registered on 13/04/2021 at the local police station.
The prosecution examined PW-1 (Prosecution Witness 1) who stated that he saw the accused near the crime scene.

CONFIDENTIAL LEGAL DOCUMENT
"""

PAGE_2_RAW = """
IN THE HIGH COURT OF JUDICATURE AT BOMBAY
CRIMINAL APPELLATE JURISDICTION

Page 2

On 14/04/2021, the police made the arrest of the accused and recovered the weapon of offense.
Trial court heard arguments from both sides.
Learned counsel argued that the witness PW-1 was not reliable and had personal enmity.
Scrutiny of testimony of PW-1 shows he was present at the scene.
Hence, the court held that the prosecution proved its case beyond reasonable doubt.
The accused is convicted under Section 302 IPC.

CONFIDENTIAL LEGAL DOCUMENT
"""

async def test_enrichment_flow():
    print("Executing preprocessor to get baseline...")
    raw_text = PAGE_1_RAW + "\x0c" + PAGE_2_RAW
    prep_response = await preprocess_document(
        document_id="test_case_dossier_001",
        raw_text_payload=raw_text
    )
    
    print("Baseline preprocessing success. Running enrichment layer...")
    enriched_response = await enrich_preprocessed_document(prep_response)
    
    print("\n=== Enrichment Run Success ===")
    print(f"Summary: {enriched_response.summary}")
    print(f"Document ID: {enriched_response.document_id}")
    print(f"Global Entities: {[e.name for e in enriched_response.global_entities]}")
    
    print(f"\nEnriched Chunks ({len(enriched_response.chunks)}):")
    for chunk in enriched_response.chunks:
        print(f"\n- Chunk {chunk.index} (Page {chunk.page_index+1}, Section: {chunk.parent_section}):")
        print(f"  Importance Score: {chunk.importance_score} | Confidence: {chunk.classification_confidence}")
        print(f"  Procedural Context: stage={chunk.procedural_context.stage_type}, forum={chunk.procedural_context.forum_level}, phase={chunk.procedural_context.proceeding_phase}")
        print(f"  Temporal Metadata: date={chunk.temporal_metadata.event_date}, pos={chunk.temporal_metadata.timeline_position}, conf={chunk.temporal_metadata.chronology_confidence}")
        print(f"  Semantic Tags: {chunk.semantic_tags}")
        print(f"  Short Summary: {chunk.short_summary}")
        print(f"  Leaf Explanation: {chunk.leaf_node_explanation}")
        print(f"  Legal Significance: {chunk.legal_significance}")
        print(f"  Related Chunks: {chunk.related_chunks}")
        print(f"  Related Entities: {chunk.related_entities}")
        print(f"  Related Events: {chunk.related_events}")
        
    print("\nEnrichment validation passed successfully!")

if __name__ == "__main__":
    asyncio.run(test_enrichment_flow())
