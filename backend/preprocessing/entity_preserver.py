from typing import List, Dict, Any, Set

class EntityPreserver:
    """
    Stage 4: Entity Preservation Mapping.
    Shields critical legal entities from accidental modification
    during whitespace cleanups, regex replacements, and line merges.
    """
    def __init__(self, entities: List[Dict[str, Any]]):
        self.protected_names: Set[str] = {entity['name'] for entity in entities}
        self.preservation_map: Dict[str, str] = {}
        
        # Build token mappings if needed to preserve exact character spacing
        for name in self.protected_names:
            # Create a slug (e.g. __SEC_376_IPC__)
            slug = f"__PROTECTED_{len(self.preservation_map)}__"
            self.preservation_map[name] = slug

    def mask_entities(self, text: str) -> str:
        """Replace actual names with protected placeholder slugs"""
        if not text:
            return ""
        masked = text
        for name, slug in self.preservation_map.items():
            # Escape regex special characters in names
            escaped_name = re_escape(name)
            masked = re_sub_boundary(escaped_name, slug, masked)
        return masked

    def unmask_entities(self, text: str) -> str:
        """Swap placeholders back to their original preserved representation"""
        if not text:
            return ""
        unmasked = text
        for name, slug in self.preservation_map.items():
            unmasked = unmasked.replace(slug, name)
        return unmasked

def re_escape(text: str) -> str:
    import re
    return re.escape(text)

def re_sub_boundary(pattern: str, replacement: str, text: str) -> str:
    import re
    # Match pattern respecting word boundaries
    return re.sub(rf'\b{pattern}\b', replacement, text)
