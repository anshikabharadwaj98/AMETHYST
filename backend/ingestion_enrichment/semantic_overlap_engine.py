from typing import List, Dict, Any

def map_semantic_overlaps(all_chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Stage 5: Semantic Overlap Engine.
    Maps typed semantic relationships, shared entities, and shared dates across all chunks.
    Updates the collection in-place.
    """
    for i, chunk in enumerate(all_chunks):
        related_chunks = []
        related_entities = set()
        related_events = set()
        
        entities_A = set(chunk.get("entities", []))
        dates_A = set(chunk.get("timeline_signals", []))
        section_A = chunk.get("parent_section")
        
        for j, other_chunk in enumerate(all_chunks):
            if i == j:
                continue
                
            entities_B = set(other_chunk.get("entities", []))
            dates_B = set(other_chunk.get("timeline_signals", []))
            section_B = other_chunk.get("parent_section")
            
            # Intersection checks
            shared_entities = entities_A.intersection(entities_B)
            shared_dates = dates_A.intersection(dates_B)
            
            score = 0.0
            rel_type = "thematic_link"
            
            if shared_entities:
                score += len(shared_entities) * 2.0
                rel_type = "entity_continuity"
                related_entities.update(shared_entities)
                
            if shared_dates:
                score += len(shared_dates) * 1.5
                rel_type = "chronology"
                related_events.update(shared_dates)
                
            # If adjacent and share the same parent section
            if section_A == section_B and abs(i - j) == 1:
                score += 1.0
                rel_type = "semantic_adjacency"
                
            if score > 0:
                confidence = min(1.0, score / 10.0)
                related_chunks.append({
                    "target_id": other_chunk["chunk_id"],
                    "relationship_type": rel_type,
                    "confidence": round(confidence, 2)
                })
                
        chunk["related_chunks"] = related_chunks
        chunk["related_entities"] = sorted(list(related_entities))
        chunk["related_events"] = sorted(list(related_events))
        
    return all_chunks
