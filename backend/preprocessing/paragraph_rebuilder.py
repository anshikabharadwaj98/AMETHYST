import re
from typing import List

def rebuild_paragraphs(pages_text: List[str]) -> List[str]:
    """
    Stage 10: Paragraph Reconstruction.
    Groups lines into clean legal paragraphs using double newlines and
    list index indicators to preserve reasoning context boundaries.
    """
    rebuilt_pages: List[str] = []
    
    # Matches list items or sub-sections (e.g. "12.", "(iii)", "(a)")
    list_item_regex = re.compile(r'^\s*(?:\d+\.|\([a-zA-Z0-9]+\)|[a-zA-Z]\.)\s+')

    for page_text in pages_text:
        if not page_text:
            rebuilt_pages.append("")
            continue
            
        lines = page_text.split('\n')
        paragraphs: List[str] = []
        current_paragraph: List[str] = []
        
        for line in lines:
            trimmed = line.strip()
            if not trimmed:
                if current_paragraph:
                    paragraphs.append(" ".join(current_paragraph))
                    current_paragraph = []
                continue
                
            # If the line starts with a list item indicator, it is a new paragraph boundary
            if list_item_regex.match(trimmed):
                if current_paragraph:
                    paragraphs.append(" ".join(current_paragraph))
                current_paragraph = [trimmed]
            else:
                current_paragraph.append(trimmed)
                
        if current_paragraph:
            paragraphs.append(" ".join(current_paragraph))
            
        # Rejoin paragraphs with clear double newlines
        rebuilt_pages.append("\n\n".join(paragraphs))
        
    return rebuilt_pages
