from typing import List
from collections import Counter

def remove_headers_footers(pages_text: List[str]) -> List[str]:
    """
    Stage 6: Header & Footer Removal.
    Detects repeated headers/footers appearing across multiple pages.
    Strips lines that appear on > 70% of the document pages.
    """
    if len(pages_text) <= 2:
        # Cannot calculate frequencies reliably for very short documents
        return pages_text

    # 1. Count all individual lines across all pages
    line_counts = Counter()
    total_pages = len(pages_text)
    
    for page_text in pages_text:
        if not page_text:
            continue
        # Split text into lines, trimming spacing
        lines = [line.strip() for line in page_text.split('\n') if line.strip()]
        # Add unique lines per page to counter (to count page-frequency, not line repetitions on same page)
        line_counts.update(set(lines))

    # 2. Identify header/footer candidates appearing on > 70% of pages
    frequency_threshold = total_pages * 0.70
    headers_footers = {
        line for line, count in line_counts.items() 
        if count >= frequency_threshold and not line.isdigit() # Avoid catching simple raw numbers (though page numbers are handled separately)
    }

    # 3. Strip these lines from all pages
    cleaned_pages: List[str] = []
    for page_text in pages_text:
        if not page_text:
            cleaned_pages.append("")
            continue
            
        lines = page_text.split('\n')
        filtered_lines = [
            line for line in lines 
            if line.strip() not in headers_footers
        ]
        cleaned_pages.append('\n'.join(filtered_lines))
        
    return cleaned_pages
