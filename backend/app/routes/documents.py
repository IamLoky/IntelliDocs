import os
import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException

from app import state
from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.text_chunker import chunk_text
from app.database import save_document
from app.database import delete_document as delete_document_from_db


router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    document_id = str(uuid.uuid4())

    # Save uploaded PDF temporarily
    upload_dir = "data/uploads"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(
        upload_dir,
        f"{document_id}.pdf"
    )

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        with open(file_path, "wb") as f:
            f.write(contents)

        # Extract text
        pages = extract_text_from_pdf(file_path)

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No extractable text found in the PDF."
            )

        # Generate chunks
        chunks = chunk_text(pages)

        # Generate embeddings
        texts = [chunk["text"] for chunk in chunks]
        embeddings = state.embedder.generate_embeddings(texts)

        # Store chunks and embeddings
        state.vector_store.add_chunks(
            chunks=chunks,
            embeddings=embeddings,
            document_id=document_id,
            filename=file.filename
        )

        document = {
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": len(chunks)
        }

        save_document(document, chunks, embeddings)

        state.documents.append(document)

        return {
            "document_id": document_id,
            "filename": file.filename,
            "total_pages": len(pages),
            "total_chunks": len(chunks),
            "message": "Document uploaded and indexed successfully."
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )

    finally:
        await file.close()


@router.get("/")
def list_documents():
    return {
        "total_documents": len(state.documents),
        "documents": state.documents
    }


@router.delete("/{document_id}")
def remove_document(document_id: str):

    document_exists = any(
        doc["document_id"] == document_id
        for doc in state.documents
    )

    if not document_exists:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Delete from database
    delete_document_from_db(document_id)

    # Delete from in-memory vector store
    state.vector_store.delete_document(document_id)

    # Remove document metadata
    state.documents = [
        doc for doc in state.documents
        if doc["document_id"] != document_id
    ]

    return {
        "message": "Document deleted successfully.",
        "document_id": document_id
    }
