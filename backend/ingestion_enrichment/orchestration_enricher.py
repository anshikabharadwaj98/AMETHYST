import time
from typing import List, Dict, Any
from backend.ingestion_enrichment.chunk_classifier import classify_chunk
from backend.ingestion_enrichment.secondary_role_mapper import map_secondary_roles
from backend.ingestion_enrichment.semantic_tag_generator import generate_semantic_tags
from backend.ingestion_enrichment.semantic_tag_normalizer import normalize_tags
from backend.ingestion_enrichment.vector_registry_router import route_vector_registry
from backend.ingestion_enrichment.importance_scorer import calculate_importance_score
from backend.ingestion_enrichment.context_summarizer import generate_context_summaries
from backend.ingestion_enrichment.confidence_engine import calculate_confidence_hierarchy
from backend.ingestion_enrichment.orchestration_trace_engine import generate_orchestration_trace

def enrich_chunks(
    raw_chunks: List[Dict[str, Any]],
    document_id: str
) -> List[Dict[str, Any]]:
    """
    Stage 6: Orchestration Enricher.
    Coordinates the execution of modular enrichment pipelines on each chunk.
    Enforces robust error margins and fallback degradation rules.
    """
    enriched_chunks = []
    
    for chunk in raw_chunks:
        start_time = time.time()
        text = chunk["text"]
        parent_sec = chunk["parent_section"]
        entities = chunk["entities"]
        
        status = {
            "classification": "success",
            "importance_scoring": "success",
            "semantic_tagging": "success",
            "overlap_mapping": "success",
            "chronology_ranking": "success",
            "summarization": "success",
            "vector_registry": "success"
        }
        
        steps = []
        
        # 1. Core Role classification (stable low-resolution taxonomy)
        role_source = "regex_rules"
        try:
            role, fallback_role, role_conf = classify_chunk(text, parent_sec)
            steps.append("classification")
            if fallback_role:
                role_source = "section_fallback"
        except Exception:
            role, fallback_role, role_conf = "other", "classification_error", 0.0
            role_source = "error_handler"
            status["classification"] = "failure"
            
        # 2. Secondary hybrid roles mapper
        try:
            sec_roles_raw = map_secondary_roles(role, text)
            secondary_roles = [{"role": sr["role"], "confidence": sr["confidence"]} for sr in sec_roles_raw]
            steps.append("secondary_role_mapping")
        except Exception:
            secondary_roles = []
            status["overlap_mapping"] = "partial_failure"
            
        # 3. High-resolution Semantic Tagging
        semantic_source = "lexicon_fusion"
        try:
            tags_raw = generate_semantic_tags(text, entities, chunk.get("procedural_context", {}))
            semantic_tags = normalize_tags(tags_raw)
            steps.append("semantic_tagging")
        except Exception:
            semantic_tags = []
            semantic_source = "error_fallback"
            status["semantic_tagging"] = "failure"
            
        # 4. Vector Registry Router
        try:
            vector_registry_id = route_vector_registry(document_id, chunk["chunk_id"], text)
            steps.append("vector_routing")
        except Exception:
            vector_registry_id = f"{document_id}#{chunk['chunk_id']}#error"
            status["vector_registry"] = "failure"
            
        # 5. Importance Scorer
        try:
            score = calculate_importance_score(role, text)
            steps.append("importance_scoring")
        except Exception:
            score = 5.0
            status["importance_scoring"] = "failure"
            
        # 6. Context Summarization (Short summaries, UI descriptions)
        try:
            summaries = generate_context_summaries(role, text, entities)
            steps.append("summarization")
        except Exception:
            summaries = {
                "short_summary": text[:100] + "..." if len(text) > 100 else text,
                "leaf_node_explanation": "Error generating explanation.",
                "legal_significance": "Error generating significance."
            }
            status["summarization"] = "failure"
            
        # 7. Confidence scores calculation
        chronology_conf = chunk.get("temporal_metadata", {}).get("chronology_confidence", 0.0)
        confidences = calculate_confidence_hierarchy(
            classification_confidence=role_conf,
            semantic_tags=semantic_tags,
            related_chunks=chunk.get("related_chunks", []),
            chronology_confidence=chronology_conf
        )
        
        # 8. Time execution computation
        execution_time_ms = (time.time() - start_time) * 1000.0
        
        # 9. Audit trace construction
        relationship_source = "overlap_scores" if chunk.get("related_chunks") else "none"
        trace = generate_orchestration_trace(
            execution_time_ms=execution_time_ms,
            worker_id="orchestration_worker_0",
            steps_executed=steps,
            role_source=role_source,
            semantic_source=semantic_source,
            relationship_source=relationship_source,
            provenance_source="raw_document"
        )
        
        # 10. Compile final chunk structure
        enriched_chunk = {
            "chunk_id": chunk["chunk_id"],
            "chunk_role": role,
            "fallback_role": fallback_role,
            "secondary_roles": secondary_roles,
            "semantic_tags": semantic_tags,
            "parent_section": parent_sec,
            "page_index": chunk["page_index"],
            "index": chunk["index"],
            "classification_confidence": role_conf,
            "role_confidence": confidences["role_confidence"],
            "semantic_confidence": confidences["semantic_confidence"],
            "relationship_confidence": confidences["relationship_confidence"],
            "chronology_confidence": confidences["chronology_confidence"],
            "importance_score": score,
            "relationship_strength": chunk.get("relationship_strength", {}),
            "semantic_overlap_scores": chunk.get("semantic_overlap_scores", {}),
            "related_chunks": chunk.get("related_chunks", []),
            "related_entities": chunk.get("related_entities", []),
            "related_events": chunk.get("related_events", []),
            "short_summary": summaries["short_summary"],
            "leaf_node_explanation": summaries["leaf_node_explanation"],
            "legal_significance": summaries["legal_significance"],
            "entity_refs": entities,
            "procedural_context": chunk.get("procedural_context", {}),
            "temporal_metadata": chunk.get("temporal_metadata", {}),
            "vector_registry_id": vector_registry_id,
            "raw_text": text,
            "processing_status": status,
            "orchestration_trace": trace
        }
        
        enriched_chunks.append(enriched_chunk)
        
    return enriched_chunks
