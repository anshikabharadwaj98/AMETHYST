import re
from typing import List

# Broad, domain-agnostic legal terminology lexicon
LEGAL_LEXICON = [
    # Criminal/Procedural
    "bail", "custody", "murder", "rape", "assault", "conspiracy",
    # Civil/Corporate
    "contract", "covenant", "breach", "indemnity", "liability", "injunction", "arbitration",
    "possession", "damages", "specific performance", "agreement",
    # Constitutional/Public Law
    "writ", "fundamental rights", "equality", "ultra vires", "mandamus", "discretion", "amendment",
    # Tax/Financial
    "assessment", "levy", "duty", "exemption", "income", "excise", "customs", "disallowance",
    # General/Admissibility
    "jurisdiction", "maintainability", "limotive", "limitation", "precedent", "admissibility",
    "evidentiary", "testimony", "deposition", "exhibit"
]

def generate_semantic_focus(text: str) -> List[str]:
    """
    Stage 3: Semantic Focus Generator.
    Extracts key domain-agnostic legal keywords and capitalized proper legal names.
    """
    if not text:
        return []
        
    focus_tags = set()
    text_lower = text.lower()
    
    # 1. Match from our domain-agnostic legal lexicon
    for term in LEGAL_LEXICON:
        # Match single or plural variations
        if re.search(rf'\b{term}s?\b', text_lower):
            focus_tags.add(term)
            
    # 2. Extract multi-word capitalized phrases (Proper Nouns, Statutes, Organizations)
    capitalized_phrases = re.findall(r'\b[A-Z][a-zA-Z0-9]+(?:\s+[A-Z][a-zA-Z0-9]+)+\b', text)
    for phrase in capitalized_phrases:
        if not any(stop in phrase.lower() for stop in ["confidential", "legal document", "page"]):
            focus_tags.add(phrase.strip())
            
    # 3. Extract witness/exhibit codes
    witnesses = re.findall(r'\b(?:PW|DW|CW)\b[-–\s]*\d+', text, re.IGNORECASE)
    for wit in witnesses:
        normalized_wit = re.sub(r'\s+', '', wit).upper()
        focus_tags.add(normalized_wit)
        
    return sorted(list(focus_tags))
