import re
from typing import List, Dict, Any

def detect_procedural_events(text: str, page_idx: int) -> List[Dict[str, Any]]:
    """
    Stage 13: Procedural Event Detection.
    Identifies statutory procedural milestones (FIR, Arrest, Chargesheet, Bail, Appeal, etc.)
    and outputs them with local context for AI interpretation.
    """
    events: List[Dict[str, Any]] = []
    
    # Milestone triggers
    milestones = {
        'FIR registered': r'\b(?:FIR|first\s+information\s+report)\b.*\b(?:registered|lodged|filed|recorded)\b',
        'Arrest made': r'\b(?:arrested|apprehended|taken\s+into\s+custody)\b',
        'Chargesheet filed': r'\b(?:chargesheet|charge\s+sheet|charge-sheet|final\s+report)\b.*\b(?:filed|submitted|presented)\b',
        'Bail decision': r'\b(?:bail|anticipatory\s+bail)\b.*\b(?:granted|rejected|dismissed|allowed)\b',
        'Appeal filed': r'\b(?:appeal|petition)\b.*\b(?:preferred|filed|presented)\b',
        'Acquittal': r'\b(?:acquitted|acquits|acquittal)\b',
        'Conviction': r'\b(?:convicted|convict|conviction|sentenced)\b'
    }

    for name, pattern in milestones.items():
        regex = re.compile(pattern, re.IGNORECASE)
        for match in regex.finditer(text):
            start = max(0, match.start() - 50)
            end = min(len(text), match.end() + 50)
            context = text[start:end].replace('\n', ' ').strip()
            
            events.append({
                'event_name': name,
                'snippet': f"...{context}...",
                'page_index': page_idx
            })
            
    return events
