from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

from backend.schemas.request import PreprocessRequest
from backend.schemas.response import MasterPreprocessingResponse
from backend.schemas.enrichment import MasterEnrichedResponse
from backend.preprocessing.pipeline import preprocess_document
from backend.ingestion_enrichment.pipeline import enrich_preprocessed_document

app = FastAPI(
    title="AI Legal Case Preprocessing & Ingestion Engine",
    description="Deterministic structural, chronological, and entity-preserving preprocessing & semantic enrichment pipeline.",
    version="1.1.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/preprocess", response_model=MasterPreprocessingResponse)
async def preprocess_json(request: PreprocessRequest):
    """
    Ingest document and preprocess it using file_path or raw_text_payload.
    """
    try:
        response = await preprocess_document(
            document_id=request.document_id,
            file_path=request.file_path,
            raw_text_payload=request.raw_text_payload
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/preprocess/file", response_model=MasterPreprocessingResponse)
async def preprocess_file(
    document_id: str = Form(..., description="Unique ID of the document"),
    file: UploadFile = File(..., description="PDF file to be preprocessed")
):
    """
    Ingest PDF file directly and preprocess it.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    try:
        file_bytes = await file.read()
        response = await preprocess_document(
            document_id=document_id,
            file_bytes=file_bytes
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/enrich", response_model=MasterEnrichedResponse)
async def enrich_preprocessed_payload(prep_response: MasterPreprocessingResponse):
    """
    Apply semantic enrichment overlay on top of preprocessed response payload.
    """
    try:
        enriched = await enrich_preprocessed_document(prep_response)
        return enriched
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/preprocess/enriched", response_model=MasterEnrichedResponse)
async def preprocess_and_enrich_json(request: PreprocessRequest):
    """
    Combined pipeline: Ingest, preprocess, and enrich document.
    """
    try:
        prep_response = await preprocess_document(
            document_id=request.document_id,
            file_path=request.file_path,
            raw_text_payload=request.raw_text_payload
        )
        enriched = await enrich_preprocessed_document(prep_response)
        return enriched
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/preprocess/enriched/file", response_model=MasterEnrichedResponse)
async def preprocess_and_enrich_file(
    document_id: str = Form(..., description="Unique ID of the document"),
    file: UploadFile = File(..., description="PDF file to be preprocessed & enriched")
):
    """
    Combined pipeline: Ingest PDF file, preprocess, and enrich it.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    try:
        file_bytes = await file.read()
        prep_response = await preprocess_document(
            document_id=document_id,
            file_bytes=file_bytes
        )
        enriched = await enrich_preprocessed_document(prep_response)
        return enriched
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

from fastapi.responses import RedirectResponse

@app.get("/")
def read_root():
    """Redirect to Swagger UI documentation."""
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "legal-preprocessing-engine"}

