import re
from typing import Dict, Any

def generate_context_summaries(chunk_role: str, text: str, entities: list) -> Dict[str, str]:
    """
    Stage 6: Context Summarizer.
    Generates domain-agnostic summaries, leaf explanations, and legal significance annotations.
    """
    if not text:
        return {
            "short_summary": "",
            "leaf_node_explanation": "",
            "legal_significance": ""
        }
        
    # 1. Generate short_summary: Extract first sentence or truncate at 150 chars
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    first_sentence = sentences[0] if sentences else text
    if len(first_sentence) > 150:
        short_summary = first_sentence[:147] + "..."
    else:
        short_summary = first_sentence
        
    # 2. Map explanation templates by universal chunk role
    explanations = {
        'case_metadata': "Captures administrative credentials, jurisdiction metrics, and cause title details identifying the case parties.",
        'factual_background': "Provides the undisputed chronological background and factual matrix of the case.",
        'factual_allegation': "Exposes the specific allegations, claims, or accusations detailing the dispute narrative.",
        'procedural_history': "Traces the litigation path, documenting filings, lower court orders, and interim relief steps.",
        'legal_issue': "Identifies the core legal conflicts or questions framed by the forum for determination.",
        'prosecution_argument': "Summarizes the contentions, claims, or statutory interpretations raised by the plaintiff/prosecutor.",
        'defense_argument': "Summarizes the defenses, denials, or cross-contentions raised by the respondent/defendant.",
        'court_reasoning': "Records the analytical logic, statutory interpretation, and evidence evaluation of the court.",
        'judicial_observation': "Highlights obiter dicta and general remarks expressed by the judges during analysis.",
        'evidence_reference': "Documents depositions, exhibits, witness statements, or scientific reports admitted during proceedings.",
        'statutory_reference': "Cites specific statutes, sections, rules, or legislative provisions central to the case.",
        'precedent_reference': "Reviews prior judgments and binding decisions cited by counsel or the court.",
        'judgment': "Declares the final decree, sentencing, acquittal, or order disposing of the case.",
        'timeline_event': "Pinpoints specific dates of events, incidents, or procedural milestones in the chronology.",
        'impact_analysis': "Evaluates the broader doctrinal value and jurisprudential significance of the ruling."
    }
    
    # 3. Map legal significance templates
    significance_map = {
        'case_metadata': "Provides the regulatory background, establishing the forum level and the initial authority of the proceeding.",
        'factual_background': "Establishes the undisputed background narrative of the legal dispute.",
        'factual_allegation': "Establishes the factual framework against which statutory violations or liability claims are evaluated.",
        'procedural_history': "Documents compliance with statutory limitation timelines and due process criteria.",
        'legal_issue': "Defines the boundary of the court's jurisdiction and the specific issues to be resolved.",
        'prosecution_argument': "Establishes the burden of proof details and claims of the moving party.",
        'defense_argument': "Defines the defense position and grounds of resistance to liability or charges.",
        'court_reasoning': "Contains the ratio decidendi explaining why the court accepted or rejected specific contentions.",
        'judicial_observation': "Provides guidance on legal doctrines and future statutory applications, though not strictly binding.",
        'evidence_reference': "Provides factual proof of events, serving as the basis for judicial findings of fact.",
        'statutory_reference': "Provides the legislative boundaries and statutory elements governing the dispute.",
        'precedent_reference': "Establishes continuity under stare decisis and interprets similar legal issues.",
        'judgment': "Acts as the binding final command of the forum, resolving the litigation with res judicata force.",
        'timeline_event': "Critical for establishing chronology continuity and factual timelines.",
        'impact_analysis': "Assesses how this decision shapes the legal landscape, precedents, and public policy."
    }
    
    explanation = explanations.get(chunk_role, "Contextual chunk providing narrative or legal details supporting the case understanding.")
    legal_sig = significance_map.get(chunk_role, "Provides secondary factual context surrounding the legal issues.")
    
    # 4. Inject dynamic entity references
    if entities:
        entity_list = ", ".join(entities[:3])
        if len(entities) > 3:
            entity_list += f" and {len(entities) - 3} other(s)"
            
        explanation += f" Relates to: {entity_list}."
        legal_sig += f" Critical for evaluating context around {entity_list}."
        
    return {
        "short_summary": short_summary,
        "leaf_node_explanation": explanation,
        "legal_significance": legal_sig
    }
