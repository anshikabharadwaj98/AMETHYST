from typing import List, Dict, Any

def map_relationships(all_chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Stage 4: Relationship Mapper.
    Generates relationships and overlap scores between chunks based on entities, dates, and layouts.
    Updates the chunks collection in-place.
    """
    for i, chunk in enumerate(all_chunks):
        related_chunks_list = []
        related_entities = set()
        related_events = set()
        relationship_strength = {}
        semantic_overlap_scores = {}
        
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
            
            if shared_entities:
                score += len(shared_entities) * 2.0
                related_entities.update(shared_entities)
                
            if shared_dates:
                score += len(shared_dates) * 1.5
                related_events.update(shared_dates)
                
            # Adjacency check
            if section_A == section_B and abs(i - j) == 1:
                score += 1.0
                
            if score > 0:
                confidence = min(1.0, score / 10.0)
                other_id = other_chunk["chunk_id"]
                related_chunks_list.append(other_id)
                relationship_strength[other_id] = round(confidence, 2)
                semantic_overlap_scores[other_id] = round(confidence, 2)
                
        chunk["related_chunks"] = sorted(related_chunks_list)
        chunk["related_entities"] = sorted(list(related_entities))
        chunk["related_events"] = sorted(list(related_events))
        chunk["relationship_strength"] = relationship_strength
        chunk["semantic_overlap_scores"] = semantic_overlap_scores
        
    return all_chunks
