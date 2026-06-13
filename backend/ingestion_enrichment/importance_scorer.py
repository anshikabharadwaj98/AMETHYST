import re

def calculate_importance_score(chunk_role: str, text: str) -> float:
    """
    Stage 2: Importance Scoring.
    Assigns a priority weight from 0.0 to 10.0 based on structural/doctrinal relevance.
    """
    if not text:
        return 0.0
        
    # 1. Base scores mapped by universal abstract role
    base_scores = {
        'judgment': 8.5,
        'court_reasoning': 8.0,
        'impact_analysis': 7.5,
        'legal_issue': 7.5,
        'statutory_reference': 7.0,
        'precedent_reference': 7.0,
        'evidence_reference': 6.0,
        'prosecution_argument': 6.0,
        'defense_argument': 6.0,
        'judicial_observation': 6.0,
        'factual_background': 5.0,
        'factual_allegation': 5.0,
        'timeline_event': 4.0,
        'procedural_history': 3.0,
        'case_metadata': 3.0
    }
    
    score = base_scores.get(chunk_role, 5.0)
    text_lower = text.lower()
    
    # 2. Add structural bonuses for high-value legal signals
    # Constitutional articles
    if re.search(r'\b(article|art\.)\s+\d+\b', text_lower) or "constitution" in text_lower:
        score += 2.0
        
    # Statutory sections / enactments
    if re.search(r'\b(section|sec\.|u/s|rule|act)\s+\d+\b', text_lower):
        score += 1.5
        
    # Evidentiary proof / witness / exhibits / documentary citations
    if re.search(r'\b(pw|dw|cw)\b[-–\s]*\d+|\bexhibit\b|\bdeposition\b|\btestimony\b', text_lower):
        score += 1.0
        
    # 3. Ensure score is clamped strictly between 0.0 and 10.0
    return round(max(0.0, min(10.0, score)), 2)
