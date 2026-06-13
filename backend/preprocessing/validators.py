from typing import Dict, Any
from backend.schemas.response import MasterPreprocessingResponse

def validate_preprocessed_output(data: Dict[str, Any]) -> MasterPreprocessingResponse:
    """
    Stage 15: Schema validation wrapper.
    Ensures the final output matches the Pydantic data contract MasterPreprocessingResponse.
    """
    return MasterPreprocessingResponse.model_validate(data)
