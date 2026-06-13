import re
from typing import List, Dict, Any

LEGAL_LEXICON = [
    "murder", "rape", "assault", "bail", "custody", "forgery",
    "contract", "covenant", "liability", "injunction", "arbitration", "damages", "breach", "specific performance",
    "writ", "equality", "fundamental rights", "judicial review", "ultra vires", "federalism",
    "assessment", "levy", "duty", "exemption", "income", "excise", "customs", "disallowance"
]

def generate_semantic_tags(text: str, entities: List[str], procedural_context: Dict[str, str]) -> List[str]:
    """
    Stage 3: Semantic Tag Generator.
    Fuses noun-phrases, entities, and procedural context into context-rich tags.
    """
    if not text:
        return []
        
    tags = set()
    text_lower = text.lower()
    
    # 1. Match from multi-domain lexicon
    for term in LEGAL_LEXICON:
        if re.search(rf'\b{term}s?\b', text_lower):
            tags.add(term)
            
    # 2. Extract multi-word capitalized phrases
    phrases = re.findall(r'\b[A-Z][a-zA-Z0-9]+(?:\s+[A-Z][a-zA-Z0-9]+)+\b', text)
    for phrase in phrases:
        if not any(stop in phrase.lower() for stop in ["confidential", "legal document", "page"]):
            tags.add(phrase.strip())
            
    # 3. Add entities
    for ent in entities:
        tags.add(ent)
        
    # 4. Add procedural stage type as context tag
    stage = procedural_context.get("stage_type")
    if stage and stage != "pleadings":
        tags.add(stage)
        
    return sorted(list(tags))
