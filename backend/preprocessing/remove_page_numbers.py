import re
from typing import List

def remove_page_numbers(pages_text: List[str]) -> List[str]:
    """
    Stage 7: Page Number Removal.
    Removes page numbers, dashes, and brackets at the head/tail of lines,
    e.g. "Page 15", "- 15 -", "[15]", or lines containing only digits.
    """
    # Compiled patterns for various page number formats
    page_patterns = [
        re.compile(r'^\s*Page\s*\d+\s*(?:of\s*\d+)?\s*$', re.IGNORECASE),
        re.compile(r'^\s*[-–—]\s*\d+\s*[-–—]\s*$'),
        re.compile(r'^\s*\[\s*\d+\s*\]\s*$'),
        re.compile(r'^\s*\d+\s*$')  # Line containing only numbers
    ]

    cleaned_pages: List[str] = []
    for page_text in pages_text:
        if not page_text:
            cleaned_pages.append("")
            continue
            
        lines = page_text.split('\n')
        filtered_lines = []
        for line in lines:
            trimmed = line.strip()
            # If the line matches any page number regex, skip it
            if any(pattern.match(trimmed) for pattern in page_patterns):
                continue
            filtered_lines.append(line)
            
        cleaned_pages.append('\n'.join(filtered_lines))
        
    return cleaned_pages
