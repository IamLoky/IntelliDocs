from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_chunker import chunk_text
from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import VectorStore

# 1. Load PDF
pdf_path = "data/sample/CS670 PROJECT_REPORT.pdf"
pages = extract_text_from_pdf(pdf_path)
chunks = chunk_text(pages)

print("Pages:", len(pages))
print("Chunks:", len(chunks))

# 2. Generate embeddings
embedder = Embedder()
texts = [chunk["text"] for chunk in chunks]
embeddings = embedder.generate_embeddings(texts)

print("Embedding shape:", embeddings.shape)

# 3. Store embeddings
vector_store = VectorStore()

document_id = "test_document_1"
filename = "CS670 PROJECT_REPORT.pdf"

vector_store.add_chunks(
    chunks,
    embeddings,
    document_id,
    filename
)

print("Chunks stored:", len(chunks))

# 4. Search
query = "What is private information retrieval?"
query_embedding = embedder.generate_query_embedding(query)

results = vector_store.search(
    query_embedding,
    top_k=3,
    document_id=document_id
)

# 5. Display results
print("\nTop matching chunks:")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Page:", result["page_number"])
    print("Similarity:", round(result["score"], 4))
    print("Text:", result["text"][:300])