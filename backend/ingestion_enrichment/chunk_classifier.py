import re
from typing import Tuple, Optional

def classify_chunk(text: str, parent_section: str) -> Tuple[str, Optional[str], float]:
    """
    Stage 1: Chunk Classification.
    Classifies legal text blocks into strict low-resolution CORE_CHUNK_ROLES.
    Returns a tuple of (chunk_role, fallback_role, role_confidence).
    """
    if not text:
        return "other", "empty_block", 0.5
        
    text_lower = text.lower()
    
    # 1. Regex mapping for low-resolution categories
    rules = {
        'decision': (re.compile(r'\b(decreed|final order|conviction set aside|disposed of|appeal allowed|appeal dismissed|decree|sentenced to|acquitted|convicted)\b'), 0.95),
        'authority': (re.compile(r'\b(held in|referred to|cited|decision in|judgment of the|scrt\b|scc\b|air\b|statute|provision|section|article|sec\.|art\.)\b'), 0.90),
        'reasoning': (re.compile(r'\b(held that|observed that|we are of the view|this court noted|court observations|judicial reasoning|analysis of evidence|in our opinion)\b'), 0.90),
        'evidence': (re.compile(r'\b(pw-\d+|dw-\d+|witness|testified|deposition|exhibit|dna report|medical certificate|post-mortem|fsl report)\b'), 0.85),
        'argument': (re.compile(r'\b(submitted on behalf of|counsel argued|contention raised|petitioner submitted|respondent argued)\b'), 0.85),
        'issue': (re.compile(r'\b(legal question|points for determination|question arising|issue under dispute|issues framed)\b'), 0.85),
        'procedure': (re.compile(r'\b(bail|chargesheet|arrested|fir no\.|first information report|apprehended|suit was filed|proceedings initiated)\b'), 0.80),
        'facts': (re.compile(r'\b(factual background|facts of the case|events leading to|alleged|prosecution version)\b'), 0.80),
        'timeline': (re.compile(r'\b(date of occurrence|incident took place|on \d{1,2}[\/\.]\d{1,2}[\/\.]\d{2,4})\b'), 0.75),
        'impact': (re.compile(r'\b(ratio decidendi|precedent value|constitutional impact|broader significance)\b'), 0.70),
        'metadata': (re.compile(r'\b(jurisdiction|appellate|original jurisdiction|cause title|parties)\b'), 0.70)
    }

    # 2. Check for strong regex matches
    for role, (pattern, confidence) in rules.items():
        if pattern.search(text_lower):
            return role, None, confidence

    # 3. Fallback to Section-based mapping if no direct regex triggers
    section_mapping = {
        'PROCEDURAL': ('procedure', 0.60),
        'FACTS': ('facts', 0.60),
        'ISSUES': ('issue', 0.60),
        'ARGUMENTS': ('argument', 0.60),
        'REASONING': ('reasoning', 0.60),
        'JUDGMENT': ('decision', 0.60)
    }
    
    if parent_section in section_mapping:
        role, conf = section_mapping[parent_section]
        return role, None, conf
        
    return "other", "generic_factual_narrative", 0.40
