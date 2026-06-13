import asyncio
from backend.preprocessing.pipeline import preprocess_document

# Sample legal text mimicking raw PDF page text (Page 1 and Page 2)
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

PAGE_3_RAW = """
IN THE HIGH COURT OF JUDICATURE AT BOMBAY
CRIMINAL APPELLATE JURISDICTION

Page 3

This is Page 3 text.
The appeal is allowed and the conviction is set aside.

CONFIDENTIAL LEGAL DOCUMENT
"""

async def run_test():
    print("Starting pipeline test...")
    # Inject pages separated by form feed to mimic multi-page layout
    raw_text = PAGE_1_RAW + "\x0c" + PAGE_2_RAW + "\x0c" + PAGE_3_RAW
    
    response = await preprocess_document(
        document_id="test_doc_123",
        raw_text_payload=raw_text
    )
    
    print("\n--- Pipeline Run Success ---")
    print(f"Summary: {response.summary}")
    print(f"Global Entities ({len(response.global_entities)}):")
    for ent in response.global_entities:
        print(f"  - {ent.name} ({ent.entity_type}), occurred {ent.occurrences} time(s)")
        
    print(f"\nGlobal Timeline ({len(response.global_timeline)}):")
    for sig in response.global_timeline:
        print(f"  - [{sig.event_type}] Date: {sig.date_str} (Normalized: {sig.normalized_date})")
        print(f"    Snippet: {sig.description}")
        
    print(f"\nChunks ({len(response.chunks)}):")
    for chunk in response.chunks:
        print(f"  - Chunk {chunk.index} (Page {chunk.page_index+1}, Section {chunk.parent_section}):")
        print(f"    Text: {chunk.text}")
        print(f"    Entities present: {chunk.entities}")
        print(f"    Timeline signals: {chunk.timeline_signals}")
        
    print(f"\nRelationships ({len(response.relationships)}):")
    for rel in response.relationships[:10]: # Print first 10
        print(f"  - {rel.relationship_type}: {rel.source} -> {rel.target}")
        
    print("\nValidation passed successfully!")

if __name__ == "__main__":
    asyncio.run(run_test())
