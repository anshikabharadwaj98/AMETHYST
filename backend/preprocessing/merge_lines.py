from typing import List
import re

def merge_broken_lines(pages_text: List[str]) -> List[str]:
    """
    Stage 9: Broken Line Merging.
    Reconstructs sentence flows broken by PDF text exports.
    Merges a line with the next line if:
    - The current line does NOT end with sentence-ending punctuation (. ? ! : ;)
    - AND the next line starts with a lowercase letter or common connective words.
    - AND the line does not look like a header or section label.
    """
    merged_pages: List[str] = []
    
    # Marks of section titles or lists (e.g. "1.", "A.", "HEADING:")
    header_regex = re.compile(r'^\s*(?:[A-Z0-9]{1,4}[\.\)]|[•\-\*]|\b(?:PART|ARTICLE|SECTION|CHAP)\b)', re.IGNORECASE)
    
    for page_text in pages_text:
        if not page_text:
            merged_pages.append("")
            continue
            
        lines = page_text.split('\n')
        reconstructed_lines: List[str] = []
        
        current_buffer = ""
        
        for i in range(len(lines)):
            line = lines[i].strip()
            if not line:
                if current_buffer:
                    reconstructed_lines.append(current_buffer)
                    current_buffer = ""
                reconstructed_lines.append("") # Keep paragraph whitespace indicators
                continue
                
            if not current_buffer:
                current_buffer = line
                continue
                
            # Verify if current buffer ends with punctuation
            ends_with_punctuation = current_buffer[-1] in ('.', '?', '!', ':', ';')
            
            # Verify if next line looks like a list header or uppercase title
            looks_like_header = bool(header_regex.match(line)) or (line.isupper() and len(line) < 60)
            
            # Verify if next line starts lowercase
            starts_lowercase = line[0].islower() if line else False
            
            # If current buffer is not punctuated and the next line is a continuation (lowercase and not a header)
            if not ends_with_punctuation and not looks_like_header and (starts_lowercase or current_buffer[-1].isalpha()):
                current_buffer = f"{current_buffer} {line}"
            else:
                reconstructed_lines.append(current_buffer)
                current_buffer = line
                
        if current_buffer:
            reconstructed_lines.append(current_buffer)
            
        merged_pages.append('\n'.join(reconstructed_lines))
        
    return merged_pages
