from typing import List, Dict, Any

def generate_orchestration_trace(
    execution_time_ms: float,
    worker_id: str,
    steps_executed: List[str],
    role_source: str,
    semantic_source: str,
    relationship_source: str,
    provenance_source: str = "raw_document"
) -> Dict[str, Any]:
    """
    Stage 8: Orchestration Trace Engine.
    Builds audit traces to explain orchestration steps and downstream reasoning paths.
    """
    return {
        "execution_time_ms": round(execution_time_ms, 2),
        "worker_id": worker_id,
        "steps_executed": steps_executed,
        "provenance_source": provenance_source,
        "role_source": role_source,
        "semantic_source": semantic_source,
        "relationship_source": relationship_source
    }
