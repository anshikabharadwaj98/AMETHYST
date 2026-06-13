from typing import Dict, Any
from backend.schemas.response import MasterPreprocessingResponse
from backend.ingestion_enrichment.relationship_mapper import map_relationships
from backend.ingestion_enrichment.chronology_ranker import assign_chronology_ranks
from backend.ingestion_enrichment.orchestration_enricher import enrich_chunks

def build_enriched_json(prep_response: MasterPreprocessingResponse) -> Dict[str, Any]:
    """
    Stage 9: Ingestion JSON Builder.
    Safely compiles preprocessing responses and modular enrichment results into
    the canonical universal ingestion schema.
    """
    # 1. Transform Pydantic chunks to dictionary representations for processing
    raw_chunks = []
    for chunk in prep_response.chunks:
        raw_chunks.append({
            "chunk_id": chunk.chunk_id,
            "text": chunk.text,
            "parent_section": chunk.parent_section,
            "page_index": chunk.page_index,
            "index": chunk.index,
            "entities": chunk.entities,
            "timeline_signals": chunk.timeline_signals
        })
        
    # 2. Run global layout mapping and chronology ranking modules
    raw_chunks = map_relationships(raw_chunks)
    raw_chunks = assign_chronology_ranks(raw_chunks)
    
    # 3. Process individual chunk annotations via orchestration enricher
    enriched_chunks = enrich_chunks(raw_chunks, prep_response.document_id)
        
    # 4. Build final document metadata metrics
    document_metadata = {
        "page_count": len(set(chunk.page_index for chunk in prep_response.chunks)) if prep_response.chunks else 0,
        "chunk_count": len(enriched_chunks),
        "relationships_count": len(prep_response.relationships)
    }
    
    # 5. Assemble final response payload matching MasterEnrichedResponse
    enriched_response = {
        "document_id": prep_response.document_id,
        "document_metadata": document_metadata,
        "generation_metadata": {
            "classifier_version": "2.0.0",
            "embedding_model": "text-embedding-3-small",
            "summarizer_version": "2.0.0",
            "tagger_version": "2.0.0",
            "orchestration_version": "2.0.0",
            "schema_version": "2.0.0",
            "pipeline_version": "2.0.0"
        },
        "global_entities": [ent.model_dump() for ent in prep_response.global_entities],
        "global_timeline": [sig.model_dump() for sig in prep_response.global_timeline],
        "chunks": enriched_chunks,
        "relationships": [rel.model_dump() for rel in prep_response.relationships],
        "summary": f"Enriched {len(enriched_chunks)} chunks from document {prep_response.document_id}."
    }
    
    return enriched_response
