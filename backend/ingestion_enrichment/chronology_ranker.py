import re
from typing import List, Dict, Any, Optional

def assign_chronology_ranks(chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Stage 5: Chronology & Procedural Stage Ranker.
    Ranks chunks chronologically based on date signals and populates
    procedural_context and temporal_metadata nested structures.
    """
    # 1. Parse and rank chunks containing dates
    chunk_dates = []
    for idx, chunk in enumerate(chunks):
        dates = chunk.get("timeline_signals", [])
        if dates:
            # Use the first date for sorting
            chunk_dates.append((idx, dates[0]))
            
    def parse_to_date_key(d_str):
        match = re.search(r'\b\d{4}\b', d_str)
        year = int(match.group(0)) if match else 9999
        months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
        month_idx = 1
        for i, m in enumerate(months):
            if m in d_str.lower():
                month_idx = i + 1
                break
        day_match = re.search(r'\b\d{1,2}\b', d_str)
        day = int(day_match.group(0)) if day_match else 1
        return (year, month_idx, day)

    # Sort chronology-heavy chunks
    sorted_chunk_dates = sorted(chunk_dates, key=lambda x: parse_to_date_key(x[1]))
    
    # Map from original chunk index to chronological position
    rank_map = {}
    for rank, (original_idx, _) in enumerate(sorted_chunk_dates):
        rank_map[original_idx] = rank
        
    # 2. Iterate and build the nested structures
    for idx, chunk in enumerate(chunks):
        text_lower = chunk.get("text", "").lower()
        
        # A. Populate temporal_metadata (timeline_position is null if no dates exist)
        dates = chunk.get("timeline_signals", [])
        if dates and idx in rank_map:
            # Try to format as YYYY-MM-DD on a best-effort basis
            raw_date = dates[0]
            normalized = None
            match = re.search(r'(\d{1,2})[\/\.](\d{1,2})[\/\.](\d{4})', raw_date)
            if match:
                d, m, y = match.groups()
                normalized = f"{y}-{m.zfill(2)}-{d.zfill(2)}"
            
            chunk["temporal_metadata"] = {
                "event_date": normalized if normalized else raw_date,
                "timeline_position": rank_map[idx],
                "chronology_confidence": 0.85
            }
        else:
            chunk["temporal_metadata"] = {
                "event_date": None,
                "timeline_position": None,
                "chronology_confidence": 0.0
            }
            
        # B. Populate procedural_context
        # Stage Type Classification
        if any(w in text_lower for w in ["convicted", "acquitted", "sentenced", "disposed", "decreed", "final order"]):
            stage_type = "judgment"
        elif any(w in text_lower for w in ["appeal", "revision", "appellate", "impugned"]):
            stage_type = "appeal"
        elif any(w in text_lower for w in ["argued", "contended", "submissions", "counsel"]):
            stage_type = "argument"
        elif any(w in text_lower for w in ["hearing", "heard the", "examination", "witness"]):
            stage_type = "hearing"
        elif any(w in text_lower for w in ["plaint", "written statement", "pleaded", "pleadings"]):
            stage_type = "pleadings"
        elif any(w in text_lower for w in ["investigation", "chargesheet", "arrest", "custody", "fir"]):
            stage_type = "investigation"
        elif any(w in text_lower for w in ["filed the", "suit was", "petition preferred"]):
            stage_type = "filing"
        else:
            stage_type = "pleadings"
            
        # Forum Level Classification
        if "supreme court" in text_lower:
            forum_level = "supreme_court"
        elif "high court" in text_lower:
            forum_level = "high_court"
        elif any(w in text_lower for w in ["arbitrator", "arbitral", "sole arbitrator"]):
            forum_level = "arbitration"
        elif any(w in text_lower for w in ["tribunal", "nclt", "sat", "cat", "itrd"]):
            forum_level = "tribunal"
        else:
            forum_level = "trial_court"
            
        # Proceeding Phase Classification
        if any(w in text_lower for w in ["preliminary objection", "maintainability", "summons"]):
            proceeding_phase = "preliminary"
        elif any(w in text_lower for w in ["interim relief", "stay order", "temporary injunction", "bail"]):
            proceeding_phase = "interim"
        else:
            proceeding_phase = "final"
            
        chunk["procedural_context"] = {
            "stage_type": stage_type,
            "forum_level": forum_level,
            "proceeding_phase": proceeding_phase
        }
        
    return chunks
