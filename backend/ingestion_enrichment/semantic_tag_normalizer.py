import re
from typing import List

# Synonym mapping dictionary for legal terms
SYNONYM_MAP = {
    "ipc": "IPC",
    "indian penal code": "IPC",
    "crpc": "CrPC",
    "code of criminal procedure": "CrPC",
    "cpc": "CPC",
    "code of civil procedure": "CPC",
    "supreme court of india": "Supreme Court",
    "supreme court": "Supreme Court",
    "high court of judicature": "High Court",
    "prosecution witness": "PW",
    "defense witness": "DW"
}

def normalize_tags(tags: List[str]) -> List[str]:
    """
    Stage 3 (Sub-module): Semantic Tag Normalizer.
    Cleans, lemmatizes (basic rules), maps synonyms, and de-duplicates tags.
    """
    normalized_tags = set()
    
    for tag in tags:
        cleaned = tag.strip().strip(",.!?()[]{}")
        cleaned_lower = cleaned.lower()
        
        # 1. Map synonyms to canonical representation
        if cleaned_lower in SYNONYM_MAP:
            normalized_tags.add(SYNONYM_MAP[cleaned_lower])
            continue
            
        # 2. Check compound/multi-word stems
        mapped = False
        for syn, canonical in SYNONYM_MAP.items():
            if syn in cleaned_lower:
                cleaned = re.sub(rf'\b{syn}\b', canonical, cleaned, flags=re.IGNORECASE)
                mapped = True
                
        # 3. Apply basic lemmatization (plurals reduction)
        if not mapped:
            if cleaned.endswith("ies") and len(cleaned) > 5:
                cleaned = cleaned[:-3] + "y"
            elif cleaned.endswith("es") and len(cleaned) > 5 and cleaned[-3] in ["h", "s", "x", "z"]:
                cleaned = cleaned[:-2]
            elif cleaned.endswith("s") and not cleaned.endswith("ss") and len(cleaned) > 3:
                cleaned = cleaned[:-1]
                
        normalized_tags.add(cleaned.strip())
        
    return sorted(list(normalized_tags))
