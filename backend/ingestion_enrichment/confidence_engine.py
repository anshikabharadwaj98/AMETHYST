from typing import List, Dict

def calculate_confidence_hierarchy(
    classification_confidence: float,
    semantic_tags: List[str],
    related_chunks: List[str],
    chronology_confidence: float
) -> Dict[str, float]:
    """
    Stage 7: Confidence Engine.
    Isolates confidence margins across separate dimensions (role, tagging, links, chronology).
    Avoids flat-score anti-patterns.
    """
    # Role confidence mirrors classification confidence
    role_confidence = max(0.0, min(1.0, classification_confidence))
    
    # Semantic confidence is based on presence and strength of normalized tags
    semantic_confidence = 0.85 if len(semantic_tags) > 0 else 0.50
    if len(semantic_tags) > 3:
        semantic_confidence = 0.95
        
    # Relationship confidence based on connectivity to other chunks
    relationship_confidence = 0.80 if len(related_chunks) > 0 else 0.0
    if len(related_chunks) > 3:
        relationship_confidence = 0.90
        
    return {
        "role_confidence": role_confidence,
        "semantic_confidence": semantic_confidence,
        "relationship_confidence": relationship_confidence,
        "chronology_confidence": max(0.0, min(1.0, chronology_confidence))
    }
