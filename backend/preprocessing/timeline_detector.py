import re
from typing import List, Dict, Any

def detect_timeline_signals(text: str, page_idx: int) -> List[Dict[str, Any]]:
    """
    Stage 12: Timeline Signal Detection.
    Scans dates and incident references from text blocks to serve
    as chronological coordinates for the AI extraction layer.
    """
    signals: List[Dict[str, Any]] = []
    
    # 1. Broad regex for legal dates (e.g. 12/04/2021, 12th April 2021, 15.08.1947, 1999-12-31)
    date_patterns = [
        # 12.04.2021 or 12/04/2021
        r'\b\d{1,2}[\/\.]\d{1,2}[\/\.]\d{2,4}\b',
        # 12th April 2021 or April 12, 2021 or 12 April, 2021
        r'\b\d{1,2}(?:st|nd|rd|th)?\s+(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\s*[,]?\s*\d{4}\b',
        # April 2021 (month + year)
        r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s*[,]?\s*\d{4}\b'
    ]
    
    # Compile date patterns
    date_regex = re.compile('|'.join(date_patterns), re.IGNORECASE)
    
    # Find all date matches
    for match in date_regex.finditer(text):
        date_str = match.group(0).strip()
        
        # Determine context window around the date occurrence
        start = max(0, match.start() - 60)
        end = min(len(text), match.end() + 60)
        context = text[start:end].replace('\n', ' ').strip()
        context = f"...{context}..."
        
        # Categorize date based on keywords in context
        event_type = 'procedural'
        if any(kw in context.lower() for kw in ['incident', 'crime', 'assault', 'accident', 'murder', 'occured', 'took place']):
            event_type = 'incident'
        elif any(kw in context.lower() for kw in ['arrest', 'seized', 'police', 'investigation', 'io', 'search']):
            event_type = 'investigative'
        elif any(kw in context.lower() for kw in ['held', 'judgment', 'order', 'convicted', 'acquitted']):
            event_type = 'judicial'
            
        signals.append({
            'date_str': date_str,
            'normalized_date': normalize_date_string(date_str),
            'event_type': event_type,
            'description': context,
            'page_index': page_idx
        })
        
    return signals

def normalize_date_string(date_str: str) -> str:
    """Helper to convert common strings to YYYY-MM-DD on a best-effort basis"""
    # Simple regex mapping (we just do a few basic ones for mock verification; the AI layer interprets)
    # 12/04/2021 -> 2021-04-12
    import re
    match = re.match(r'(\d{1,2})[\/\.](\d{1,2})[\/\.](\d{4})', date_str)
    if match:
        d, m, y = match.groups()
        return f"{y}-{m.zfill(2)}-{d.zfill(2)}"
    return date_str
