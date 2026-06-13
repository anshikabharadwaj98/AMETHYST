import re
from typing import Dict, Any

class SectionDetector:
    """
    Stage 11: Legal Section Detection.
    Detects boundaries (e.g., Facts, Issues, Arguments, Reasoning, Order)
    and updates active section context dynamically as the pipeline reads paragraphs.
    """
    def __init__(self):
        # Section keywords mapping
        self.sections_keywords = {
            'PROCEDURAL': [
                r'\bprocedural\s+history\b', r'\bprosecution\s+story\b', 
                r'\bprosecution\s+case\b', r'\btrial\s+court\s+record\b'
            ],
            'FACTS': [
                r'\bfacts\s+of\s+the\s+case\b', r'\bfactual\s+background\b', 
                r'\bprosecution\s+version\b', r'\bcase\s+of\s+the\s+petitioner\b',
                r'\bprosecution\s+allegations\b'
            ],
            'ISSUES': [
                r'\bissues\s+before\s+the\s+court\b', r'\bpoints\s+for\s+determination\b', 
                r'\bquestion\s+arising\s+for\s+consideration\b', r'\bissue\s+under\s+dispute\b'
            ],
            'ARGUMENTS': [
                r'\blearned\s+counsel\s+submitted\b', r'\blearned\s+counsel\s+argued\b', 
                r'\bit\s+was\s+contended\b', r'\blearned\s+counsel\s+for\s+the\s+petitioner\b',
                r'\bsubmission\s+on\s+behalf\s+of\b', r'\bcontention\s+raised\b'
            ],
            'REASONING': [
                r'\bheld\s+that\b', r'\bcourt\s+observations\b', r'\bwe\s+have\s+considered\b',
                r'\banalysis\s+of\s+evidence\b', r'\bdiscussion\s+on\s+merits\b', 
                r'\bscrutiny\s+of\s+testimony\b', r'\bjudicial\s+reasoning\b'
            ],
            'JUDGMENT': [
                r'\bjudgment\s+and\s+order\b', r'\bdisposed\s+of\b', r'\bheld\s+guilty\b',
                r'\bacquitted\s+of\b', r'\bsentenced\s+to\b', r'\bappeal\s+is\s+allowed\b',
                r'\bappeal\s+is\s+dismissed\b', r'\bconvicted\s+under\b'
            ]
        }
        
        # Compile patterns for fast checking
        self.patterns = {
            sec: [re.compile(kw, re.IGNORECASE) for kw in kws]
            for sec, kws in self.sections_keywords.items()
        }

    def detect_section(self, text: str, current_section: str = "FACTS") -> str:
        """
        Scans a text block. If keywords indicate a structural shift, 
        returns the new section name. Otherwise, returns current_section.
        """
        if not text:
            return current_section
            
        # Give higher weight to matches at the beginning of the text block
        prefix = text[:150]
        
        for sec, regex_list in self.patterns.items():
            for regex in regex_list:
                if regex.search(prefix):
                    return sec
                    
        # Check full text if prefix search fails
        for sec, regex_list in self.patterns.items():
            for regex in regex_list:
                if regex.search(text):
                    return sec
                    
        return current_section
