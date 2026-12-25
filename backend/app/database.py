import sqlite3
import numpy as np
import os


DATABASE_PATH = "data/intellidocs.db"


def get_connection():
    os.makedirs("data", exist_ok=True)

    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Store uploaded document metadata
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            document_id TEXT PRIMARY KEY,
            filename TEXT NOT NULL,
            total_pages INTEGER,
            total_chunks INTEGER
        )
    """)

    # Store chunks and their embeddings
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id TEXT NOT NULL,
            filename TEXT NOT NULL,
            page_number INTEGER NOT NULL,
            text TEXT NOT NULL,
            embedding BLOB NOT NULL,
            FOREIGN KEY (document_id)
                REFERENCES documents(document_id)
        )
    """)

    connection.commit()
    connection.close()


def save_document(document, chunks, embeddings):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO documents (
            document_id,
            filename,
            total_pages,
            total_chunks
        )
        VALUES (?, ?, ?, ?)
    """, (
        document["document_id"],
        document["filename"],
        document["total_pages"],
        document["total_chunks"]
    ))

    for chunk, embedding in zip(chunks, embeddings):
        embedding_bytes = np.asarray(
            embedding,
            dtype=np.float32
        ).tobytes()

        cursor.execute("""
            INSERT INTO chunks (
                document_id,
                filename,
                page_number,
                text,
                embedding
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            document["document_id"],
            document["filename"],
            chunk["page_number"],
            chunk["text"],
            embedding_bytes
        ))

    connection.commit()
    connection.close()


def load_all_documents():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT document_id, filename, total_pages, total_chunks
        FROM documents
    """)

    documents = [
        {
            "document_id": row[0],
            "filename": row[1],
            "total_pages": row[2],
            "total_chunks": row[3]
        }
        for row in cursor.fetchall()
    ]

    cursor.execute("""
        SELECT document_id, filename, page_number, text, embedding
        FROM chunks
        ORDER BY id
    """)

    rows = cursor.fetchall()
    connection.close()

    chunks = []
    embeddings = []

    for document_id, filename, page_number, text, embedding_blob in rows:
        chunks.append({
            "document_id": document_id,
            "filename": filename,
            "page_number": page_number,
            "text": text
        })

        embeddings.append(
            np.frombuffer(embedding_blob, dtype=np.float32).copy()
        )

    if embeddings:
        embeddings = np.vstack(embeddings)
    else:
        embeddings = np.empty((0, 384), dtype=np.float32)

    return documents, chunks, embeddings


def delete_document(document_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM chunks WHERE document_id = ?",
        (document_id,)
    )

    cursor.execute(
        "DELETE FROM documents WHERE document_id = ?",
        (document_id,)
    )

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted
