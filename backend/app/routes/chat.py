from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app import state
from app.generation.rag_pipeline import RAGPipeline


router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    question: str
    document_id: str | None = None


@router.post("/")
def chat(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    if state.vector_store is None or not state.vector_store.chunks:
        raise HTTPException(
            status_code=400,
            detail="Please upload a document before asking questions."
        )

    if request.document_id is not None:
        document_exists = any(
            chunk["document_id"] == request.document_id
            for chunk in state.vector_store.chunks
        )

        if not document_exists:
            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

    rag = RAGPipeline(
        embedder=state.embedder,
        vector_store=state.vector_store,
        llm=state.llm
    )

    result = rag.answer_question(
        question=request.question,
        document_id=request.document_id
    )

    return result
