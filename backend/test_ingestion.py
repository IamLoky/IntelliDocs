from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_chunker import chunk_text

pdf_path = "data/sample/CS670 PROJECT_REPORT.pdf"

pages = extract_text_from_pdf(pdf_path)

print("Total pages extracted:", len(pages))

chunks = chunk_text(pages)

print("Total chunks generated:", len(chunks))

for i, chunk in enumerate(chunks[:3]):
    print(f"\nChunk {i + 1}")
    print("Page:", chunk["page_number"])
    print("Text:", chunk["text"][:200])
