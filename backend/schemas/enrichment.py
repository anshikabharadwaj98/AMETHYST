from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any, Literal
from backend.schemas.response import PreprocessedEntity, TimelineSignal, ChunkRelationship

# Layer 1: Core cognitive categories
CORE_CHUNK_ROLES = Literal[
    "metadata", "facts", "procedure", "issue", "argument", 
    "reasoning", "evidence", "authority", "decision", 
    "timeline", "impact", "other"
]

class SecondaryRole(BaseModel):
    role: str = Field(..., description="Hybrid role from CORE_CHUNK_ROLES")
    confidence: float = Field(..., description="Overlap match confidence (0.0 to 1.0)")

class SemanticRelationship(BaseModel):
    target_id: str = Field(..., description="UUID of the target semantic chunk")
    relationship_type: str = Field(..., description="Adjacency, chronology, parent_child, entity_continuity")
    confidence: float = Field(..., description="Edge connectivity confidence (0.0 to 1.0)")

class ProceduralContext(BaseModel):
    stage_type: str = Field(..., description="Abstract stage: filing, pleadings, hearing, argument, appeal, judgment, execution")
    forum_level: str = Field(..., description="Forum: trial_court, high_court, supreme_court, tribunal, arbitration")
    proceeding_phase: str = Field(..., description="Phase: preliminary, interim, final")

class TemporalMetadata(BaseModel):
    event_date: Optional[str] = Field(None, description="ISO-8601 date string or None")
    timeline_position: Optional[int] = Field(None, description="Chronological ordering index or None")
    chronology_confidence: float = Field(0.0, description="Chronology confidence (0.0 to 1.0)")

class ProcessingStatus(BaseModel):
    classification: str = Field("success", description="Status of classifier: success, partial_failure, failure")
    importance_scoring: str = Field("success", description="Status of importance scorer")
    semantic_tagging: str = Field("success", description="Status of tagger")
    overlap_mapping: str = Field("success", description="Status of overlap engine")
    chronology_ranking: str = Field("success", description="Status of ranker")
    summarization: str = Field("success", description="Status of summarizer")
    vector_registry: str = Field("success", description="Status of vector router")

class GenerationMetadata(BaseModel):
    classifier_version: str = Field("2.0.0")
    embedding_model: str = Field("text-embedding-3-small")
    summarizer_version: str = Field("2.0.0")
    tagger_version: str = Field("2.0.0")
    orchestration_version: str = Field("2.0.0")
    schema_version: str = Field("2.0.0")
    pipeline_version: str = Field("2.0.0")

class OrchestrationTrace(BaseModel):
    execution_time_ms: float = Field(..., description="Time taken to process chunk in milliseconds")
    worker_id: str = Field(..., description="Identifier of processing worker/thread")
    steps_executed: List[str] = Field(default_factory=list)
    provenance_source: str = Field("raw_document")
    role_source: str = Field(..., description="Source of chunk role classification")
    semantic_source: str = Field(..., description="Source of semantic tags extraction")
    relationship_source: str = Field(..., description="Source of relationships mapping")

class EnrichedSemanticChunk(BaseModel):
    chunk_id: str = Field(..., description="Unique UUID for this semantic chunk")
    chunk_role: CORE_CHUNK_ROLES = Field(..., description="Abstract low-resolution orchestration role")
    fallback_role: Optional[str] = Field(None, description="Dynamic fallback role string if chunk_role is other")
    secondary_roles: List[SecondaryRole] = Field(default_factory=list, description="Confidence-weighted hybrid roles")
    semantic_tags: List[str] = Field(default_factory=list, description="Normalized concept tags")
    parent_section: Optional[str] = Field(None, description="Header section this chunk belongs to")
    page_index: int = Field(..., description="Zero-based index of the page")
    index: int = Field(..., description="Index of the chunk in the document")
    classification_confidence: float = Field(..., description="Main classification confidence")
    role_confidence: float = Field(..., description="Confidence of the role classification")
    semantic_confidence: float = Field(..., description="Confidence of semantic tagging")
    relationship_confidence: float = Field(..., description="Confidence of relationship mapping")
    chronology_confidence: float = Field(..., description="Confidence of chronology ranking")
    importance_score: float = Field(..., description="Priority score (0.0 to 10.0)")
    short_summary: str = Field(..., description="Concise summary string")
    leaf_node_explanation: str = Field(..., description="Explanatory text for UI nodes")
    legal_significance: str = Field(..., description="Relevance and legal significance details")
    entity_refs: List[str] = Field(default_factory=list, description="Names of legal entities referenced")
    relationship_strength: Dict[str, float] = Field(default_factory=dict, description="Strength of relationship mapping")
    semantic_overlap_scores: Dict[str, float] = Field(default_factory=dict, description="Overlap scores mapping")
    related_chunks: List[str] = Field(default_factory=list, description="List of related chunk IDs")
    related_entities: List[str] = Field(default_factory=list, description="Shared entities list")
    related_events: List[str] = Field(default_factory=list, description="Shared dates list")
    procedural_context: ProceduralContext = Field(..., description="Litigation context")
    temporal_metadata: TemporalMetadata = Field(..., description="Temporal rankings")
    vector_registry_id: str = Field(..., description="Stable registry pointer key")
    raw_text: str = Field(..., description="Grounding source text")
    processing_status: ProcessingStatus = Field(default_factory=ProcessingStatus)
    orchestration_trace: OrchestrationTrace = Field(..., description="Run logs metadata")

class MasterEnrichedResponse(BaseModel):
    document_id: str = Field(..., description="ID of processed document")
    document_metadata: Dict[str, Any] = Field(default_factory=dict, description="Metadata of the document")
    generation_metadata: GenerationMetadata = Field(default_factory=GenerationMetadata)
    global_entities: List[PreprocessedEntity] = Field(..., description="All distinct legal entities detected")
    global_timeline: List[TimelineSignal] = Field(..., description="Chronological timeline signals detected")
    chunks: List[EnrichedSemanticChunk] = Field(..., description="Enriched semantic chunks preserving layout structure")
    relationships: List[ChunkRelationship] = Field(default_factory=list, description="Graph edges connecting chunks")
    summary: str = Field(..., description="Execution summary of preprocessing and enrichment runs")
