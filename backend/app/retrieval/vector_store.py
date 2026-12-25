import numpy as np


class VectorStore:
    def __init__(self):
        self.chunks = []
        self.embeddings = None

    def add_chunks(self, chunks, embeddings, document_id, filename):
        embeddings = np.asarray(embeddings)

        # Attach document metadata to every chunk
        enriched_chunks = []

        for chunk in chunks:
            enriched_chunks.append({
                **chunk,
                "document_id": document_id,
                "filename": filename
            })

        self.chunks.extend(enriched_chunks)

        if self.embeddings is None:
            self.embeddings = embeddings
        else:
            self.embeddings = np.vstack([
                self.embeddings,
                embeddings
            ])

    def search(self, query_embedding, top_k=3, document_id=None):
        if self.embeddings is None or not self.chunks:
            return []

        query_embedding = np.asarray(query_embedding)

        similarities = self.embeddings @ query_embedding

        # Restrict retrieval to a selected document if provided
        if document_id is not None:
            valid_indices = [
                i for i, chunk in enumerate(self.chunks)
                if chunk["document_id"] == document_id
            ]
        else:
            valid_indices = list(range(len(self.chunks)))

        if not valid_indices:
            return []

        ranked_indices = sorted(
            valid_indices,
            key=lambda i: similarities[i],
            reverse=True
        )[:top_k]

        return [
            {
                **self.chunks[i],
                "score": float(similarities[i])
            }
            for i in ranked_indices
        ]

    
    def load_existing_data(self, chunks, embeddings):
        self.chunks = chunks

        if len(embeddings) > 0:
            self.embeddings = embeddings
        else:
            self.embeddings = None

    
    def delete_document(self, document_id):
        # Find indices of chunks belonging to other documents
        keep_indices = [
            i for i, chunk in enumerate(self.chunks)
            if chunk["document_id"] != document_id
        ]

        self.chunks = [
            self.chunks[i] for i in keep_indices
        ]

        if keep_indices:
            self.embeddings = self.embeddings[keep_indices]
        else:
            self.embeddings = None


