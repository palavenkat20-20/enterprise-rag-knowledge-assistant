def create_chunks(pages, max_chars=700):
    chunks = []
    for page in pages:
        paragraphs = [
            line.strip()
            for line in page["text"].splitlines()
            if line.strip()
        ]
        current_chunk = ""
        for paragraph in paragraphs:
            if (
                current_chunk
                and len(current_chunk) + len(paragraph) + 1 > max_chars
            ):
                chunks.append({
                    "page": page["page"],
                    "text": current_chunk
                })
                current_chunk = ""
            if current_chunk:
                current_chunk += "\n"
            current_chunk += paragraph
        if current_chunk:
            chunks.append({
                "page": page["page"],
                "text": current_chunk
            })
    return chunks