from app.embeddings.embedder import Embedder
from app.retrieval.vector_store import VectorStore
from app.generation.llm import LLM
from app.database import (
    initialize_database,
    load_all_documents
)

embedder = None
vector_store = None
llm = None
documents = []


def initialize():
    global embedder, vector_store, llm, documents

    # Initialize database
    initialize_database()

    # Initialize ML components
    embedder = Embedder()
    vector_store = VectorStore()
    llm = LLM()

    # Restore previously indexed documents
    documents, chunks, embeddings = load_all_documents()

    vector_store.load_existing_data(chunks, embeddings)

    print(f"Restored {len(documents)} documents.")
    print(f"Restored {len(chunks)} chunks.")
