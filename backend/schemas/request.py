from pydantic import BaseModel, Field
from typing import Optional, List

class PreprocessRequest(BaseModel):
    document_id: str = Field(..., description="Unique ID of the document stored in database/Supabase")
    file_path: Optional[str] = Field(None, description="Optional local file path or Supabase URL to retrieve the PDF")
    raw_text_payload: Optional[str] = Field(None, description="Optional raw text input in case PDF extraction is bypassed")
