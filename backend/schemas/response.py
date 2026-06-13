from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID, uuid4

class PreprocessedEntity(BaseModel):
    name: str = Field(..., description="Normalized name of the legal entity")
    entity_type: str = Field(..., description="Category: e.g. legal_section, witness, court, judge, FIR, statute")
    page_index: int = Field(..., description="First page index where entity occurs (0-indexed)")
    occurrences: int = Field(1, description="Total count of occurrences found in document")

class TimelineSignal(BaseModel):
    date_str: str = Field(..., description="Raw date string detected in text")
    normalized_date: Optional[str] = Field(None, description="ISO-8601 formatted date if parseable")
    event_type: str = Field(..., description="Category: e.g. incident, procedural, judicial, investigative")
    description: str = Field(..., description="Context snippet around date occurrence")
    page_index: int = Field(..., description="Page index where date is located")

class SemanticChunk(BaseModel):
    chunk_id: str = Field(default_factory=lambda: str(uuid4()), description="Unique UUID for this semantic chunk")
    text: str = Field(..., description="Reconstructed text content of paragraph block")
    parent_section: str = Field(..., description="Header boundary containing this paragraph (e.g. FACT, HELD)")
    page_index: int = Field(..., description="Page index containing this chunk")
    index: int = Field(..., description="Positional index in the document chronology flow")
    entities: List[str] = Field(default_factory=list, description="List of entity names located in this chunk")
    timeline_signals: List[str] = Field(default_factory=list, description="List of date strings located in this chunk")

class ChunkRelationship(BaseModel):
    source: str = Field(..., description="UUID of source semantic chunk")
    target: str = Field(..., description="UUID of target semantic chunk")
    relationship_type: str = Field(..., description="Link type: e.g. parent_child, chronology, entity_continuity, semantic_adjacency")

class MasterPreprocessingResponse(BaseModel):
    document_id: str = Field(..., description="ID of processed document")
    global_entities: List[PreprocessedEntity] = Field(..., description="All distinct legal entities detected")
    global_timeline: List[TimelineSignal] = Field(..., description="Chronological timeline signals detected")
    chunks: List[SemanticChunk] = Field(..., description="Semantic chunks preserving layout structure")
    relationships: List[ChunkRelationship] = Field(..., description="Graph edges connecting chunks")
    summary: str = Field(..., description="Deterministic metadata summary of pipeline runs")
