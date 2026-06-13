from typing import Dict, Any
from backend.schemas.enrichment import MasterEnrichedResponse

def validate_enriched_output(data: Dict[str, Any]) -> MasterEnrichedResponse:
    """
    Stage 8: Ingestion Validation.
    Performs integrity, boundary, and conflict checks on enriched chunks.
    """
    # 1. Pydantic schema validation check
    response = MasterEnrichedResponse.model_validate(data)
    
    # 2. Extract chunk IDs for reference check
    chunk_ids = {chunk.chunk_id for chunk in response.chunks}
    
    # 3. Custom semantic validation checks
    for chunk in response.chunks:
        # Check empty summaries
        if not chunk.short_summary.strip():
            raise ValueError(f"Chunk {chunk.chunk_id} has an empty short_summary.")
            
        if not chunk.leaf_node_explanation.strip():
            raise ValueError(f"Chunk {chunk.chunk_id} has an empty leaf_node_explanation.")
            
        # Check invalid scores
        if not (0.0 <= chunk.importance_score <= 10.0):
            raise ValueError(f"Chunk {chunk.chunk_id} has an invalid importance_score {chunk.importance_score}.")
            
        if not (0.0 <= chunk.classification_confidence <= 1.0):
            raise ValueError(f"Chunk {chunk.chunk_id} has an invalid confidence score {chunk.classification_confidence}.")
            
        # Check chronology
        temp_meta = chunk.temporal_metadata
        if temp_meta.timeline_position is not None and temp_meta.timeline_position < 0:
            raise ValueError(f"Chunk {chunk.chunk_id} has an invalid negative timeline_position.")
            
        if not (0.0 <= temp_meta.chronology_confidence <= 1.0):
            raise ValueError(f"Chunk {chunk.chunk_id} has an out-of-bounds chronology_confidence.")
            
        # Check procedural context
        proc_ctx = chunk.procedural_context
        if not proc_ctx.stage_type.strip():
            raise ValueError(f"Chunk {chunk.chunk_id} has an empty stage_type in procedural_context.")
            
        if not proc_ctx.forum_level.strip():
            raise ValueError(f"Chunk {chunk.chunk_id} has an empty forum_level in procedural_context.")
            
        if not proc_ctx.proceeding_phase.strip():
            raise ValueError(f"Chunk {chunk.chunk_id} has an empty proceeding_phase in procedural_context.")
            
        # Check broken references in related_chunks
        for ref_id in chunk.related_chunks:
            if ref_id not in chunk_ids:
                raise ValueError(f"Chunk {chunk.chunk_id} references non-existent related chunk ID {ref_id}.")
                
    return response
