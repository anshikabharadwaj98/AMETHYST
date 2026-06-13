import re
from typing import List, Dict, Any

def detect_entities(pages_text: List[str]) -> List[Dict[str, Any]]:
    """
    Stage 3: Legal Entity Detection.
    Detects key legal concepts (sections, articles, witnesses, FIRs, judges, courts)
    across document pages BEFORE formatting cleanups.
    """
    entities: Dict[str, Dict[str, Any]] = {}
    
    # 1. Compile regex patterns for Indian legal structures
    patterns = {
        'legal_section': re.compile(r'\b(?:Section|Sec\.|u/s)\s+\d+(?:\s*(?:\([a-zA-Z0-9]+\))?)*(?:\s+(?:of\s+)?(?:IPC|CrPC|CPC|IEA|Indian Penal Code))?\b', re.IGNORECASE),
        'constitutional_article': re.compile(r'\b(?:Article|Art\.)\s+\d+[A-Z]?\b', re.IGNORECASE),
        'witness': re.compile(r'\b(?:PW|DW|CW)\s*[-–]?\s*\d+\b', re.IGNORECASE),
        'fir': re.compile(r'\b(?:FIR|F\.I\.R\.)\s*(?:No\.|Number)?\s*\d+(?:\s*/\s*\d+)?(?:\s+(?:of\s+)?\d{4})?\b', re.IGNORECASE),
        'judge': re.compile(r'\b(?:Justice|Hon\'ble\s+Mr\.\s+Justice)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b'),
        'court': re.compile(r'\b(?:Supreme\s+Court(?:\s+of\s+India)?|High\s+Court(?:\s+of\s+[A-Za-z]+)?|District\s+Court|Trial\s+Court)\b', re.IGNORECASE),
        'evidence': re.compile(r'\b(?:DNA\s+Report|FSL\s+Report|Post-mortem\s+Report|Autopsy\s+Report|Medical\s+Certificate|Inquest\s+Report)\b', re.IGNORECASE)
    }

    # 2. Iterate pages to scan text
    for page_idx, page_text in enumerate(pages_text):
        if not page_text:
            continue
            
        for category, regex in patterns.items():
            for match in regex.finditer(page_text):
                matched_text = match.group(0).strip()
                # Normalize name representation slightly
                normalized_name = re.sub(r'\s+', ' ', matched_text)
                
                if normalized_name in entities:
                    entities[normalized_name]['occurrences'] += 1
                else:
                    entities[normalized_name] = {
                        'name': normalized_name,
                        'entity_type': category,
                        'page_index': page_idx,
                        'occurrences': 1
                    }
                    
    return list(entities.values())
