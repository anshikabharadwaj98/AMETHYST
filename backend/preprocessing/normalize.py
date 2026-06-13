import unicodedata

def normalize_text(text: str) -> str:
    """
    Stage 2: Unicode Normalization.
    Converts text to standard NFKC representation.
    Normalizes symbols like curly quotes, ligature glyphs, and special dashes.
    """
    if not text:
        return ""
    
    # 1. Normalize unicode characters using NFKC decomposition
    normalized = unicodedata.normalize('NFKC', text)
    
    # 2. Repair common double quotation marks and dashes if NFKC didn't catch them
    normalized = normalized.replace('“', '"').replace('”', '"')
    normalized = normalized.replace('‘', "'").replace('’', "'")
    normalized = normalized.replace('—', '-') # replace em-dash
    
    return normalized
