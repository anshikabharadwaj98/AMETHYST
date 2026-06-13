from backend.schemas.response import MasterPreprocessingResponse
from backend.schemas.enrichment import MasterEnrichedResponse
from backend.ingestion_enrichment.ingestion_json_builder import build_enriched_json
from backend.ingestion_enrichment.validators import validate_enriched_output

async def enrich_preprocessed_document(prep_response: MasterPreprocessingResponse) -> MasterEnrichedResponse:
    """
    Async orchestrator for the Ingestion Enrichment Layer.
    Enhances preprocessed legal structures with semantic overlays.
    """
    # 1. Build the enriched JSON payload from preprocessing response
    enriched_data = build_enriched_json(prep_response)
    
    # 2. Run validations and return MasterEnrichedResponse
    return validate_enriched_output(enriched_data)
