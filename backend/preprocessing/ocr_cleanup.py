import re
from typing import List

def cleanup_ocr_noise(pages_text: List[str]) -> List[str]:
    """
    Stage 8: OCR Noise Cleanup.
    Repairs common scanning anomalies (e.g. 'Artic1e' -> 'Article', '1ega1' -> 'legal')
    using target replacements while leaving citation formats untouched.
    """
    # Mappings of common OCR letter corruptions (number '1' replacing 'l' or 'i', etc.)
    corrections = {
        r'\bArtic1e\b': 'Article',
        r'\b1ega1\b': 'legal',
        r'\bcounse1\b': 'counsel',
        r'\bpetiti0ner\b': 'petitioner',
        r'\bresp0ndent\b': 'respondent',
        r'\bC0urt\b': 'Court',
        r'\bappea1\b': 'appeal',
        r'\bjudgment\b': 'judgment',
        r'\bprocedura1\b': 'procedural',
        r'\bevidence\b': 'evidence'
    }

    cleaned_pages: List[str] = []
    for page_text in pages_text:
        if not page_text:
            cleaned_pages.append("")
            continue
            
        text = page_text
        for pattern, replacement in corrections.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
            
        # Remove stray formatting tokens like soft-hyphens or OCR garbage symbols
        text = text.replace('\xad', '')  # soft hyphen
        text = re.sub(r'[^\x00-\x7F]+', lambda m: m.group(0) if m.group(0).isalnum() else ' ', text) # strip non-ascii garbage unless alphanumeric
        
        cleaned_pages.append(text)
        
    return cleaned_pages
