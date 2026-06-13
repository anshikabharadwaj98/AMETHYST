import hashlib

def route_vector_registry(document_id: str, chunk_id: str, text: str) -> str:
    """
    Stage 5: Vector Registry Router.
    Generates a stable, model-independent vector registry key.
    Decouples document schemas from vector database migrations.
    """
    if not text:
        text_hash = "empty"
    else:
        text_hash = hashlib.md5(text.encode('utf-8')).hexdigest()[:12]
        
    return f"{document_id}#{chunk_id}#{text_hash}"
