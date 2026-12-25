from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_chunker import chunk_text
from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import VectorStore
from app.generation.llm import LLM
from app.generation.rag_pipeline import RAGPipeline


# 1. Load and process PDF
pdf_path = "data/sample/CS670 PROJECT_REPORT.pdf"

pages = extract_text_from_pdf(pdf_path)
chunks = chunk_text(pages)

print("Pages:", len(pages))
print("Chunks:", len(chunks))


# 2. Generate and store embeddings
embedder = Embedder()

texts = [chunk["text"] for chunk in chunks]
embeddings = embedder.generate_embeddings(texts)

vector_store = VectorStore()
document_id = "test_document_1"
filename = "CS670 PROJECT_REPORT.pdf"

vector_store.add_chunks(
    chunks,
    embeddings,
    document_id,
    filename
)

print("Document indexed successfully!")


# 3. Initialize LLM
llm = LLM()

# 4. Initialize RAG pipeline
rag = RAGPipeline(
    embedder=embedder,
    vector_store=vector_store,
    llm=llm
)


# 5. Ask a question
question = "Who invented the telephone?"

result = rag.answer_question(question)

print("\nQuestion:", result["question"])
print("\nAnswer:\n", result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(
        f"Page {source['page_number']} "
        f"(Similarity: {source['score']:.4f})"
    )
