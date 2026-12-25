def chunk_text(
    pages: list[dict],
    chunk_size: int = 500,
    overlap: int = 100
) -> list[dict]:

    chunks = []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    for page in pages:
        words = page["text"].split()

        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))

            chunk = " ".join(words[start:end])

            chunks.append({
                "text": chunk,
                "page_number": page["page_number"]
            })

            start += chunk_size - overlap

    return chunks
