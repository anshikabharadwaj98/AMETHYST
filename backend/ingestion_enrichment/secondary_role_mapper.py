import re
from typing import List, Dict, Any

def map_secondary_roles(primary_role: str, text: str) -> List[Dict[str, Any]]:
    """
    Stage 2: Secondary Role Mapper.
    Detects hybrid semantic overlaps and assigns confidence-weighted secondary roles.
    """
    if not text:
        return []
        
    text_lower = text.lower()
    secondary_roles = []
    
    # 1. Define overlaps checks
    check_rules = {
        'authority': (re.compile(r'\b(section|article|act|provision|sec\.|art\.|u/s|held in|cited)\b'), 0.85),
        'evidence': (re.compile(r'\b(pw-\d+|dw-\d+|witness|exhibit|deposition|testified|fsl|report)\b'), 0.80),
        'timeline': (re.compile(r'\b(\d{1,2}[\/\.]\d{1,2}[\/\.]\d{2,4}|date of occurrence|incident took place)\b'), 0.75),
        'impact': (re.compile(r'\b(ratio decidendi|jurisprudence|precedent|constitutional)\b'), 0.70),
        'argument': (re.compile(r'\b(contended|submitted|argued|learned counsel)\b'), 0.65),
        'reasoning': (re.compile(r'\b(held that|observed that|we note)\b'), 0.65)
    }
    
    for role, (pattern, confidence) in check_rules.items():
        if role == primary_role:
            continue
        if pattern.search(text_lower):
            secondary_roles.append({
                "role": role,
                "confidence": confidence
            })
            
    return secondary_roles
