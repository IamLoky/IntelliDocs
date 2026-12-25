class RAGPipeline:
    def __init__(self, embedder, vector_store, llm):
        self.embedder = embedder
        self.vector_store = vector_store
        self.llm = llm

    
    def answer_question(self, question: str, top_k=3, document_id=None):
        # 1. Generate query embedding
        query_embedding = self.embedder.generate_query_embedding(question)

        # 2. Retrieve relevant chunks
        results = self.vector_store.search(
            query_embedding,
            top_k=top_k,
            document_id=document_id
        )

        # 3. Filter weakly relevant results
        similarity_threshold = 0.25

        results = [
            result for result in results
            if result["score"] >= similarity_threshold
        ]

        if not results:
            return {
                "question": question,
                "answer": "I could not find sufficient information in the document.",
                "sources": []
            }

        # 4. Construct context
        context_parts = []

        for i, result in enumerate(results, start=1):
            context_parts.append(
                f"[Source {i}, Document: {result['filename']}, "
                f"Page {result['page_number']}]\n"
                f"{result['text']}"
            )

        context = "\n\n".join(context_parts)

        # 5. Construct prompt
        prompt = f"""
    You are a precise document question-answering assistant.

    STRICT RULES:
    1. Answer using ONLY the information in the provided context.
    2. Do not add outside knowledge or assumptions.
    3. Do not invent facts or make unsupported conclusions.
    4. If the context does not contain the answer, say:
    "I could not find sufficient information in the document."
    5. Keep the answer concise and factual.
    6. Cite the relevant page numbers in your answer.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

        # 6. Generate answer
        answer = self.llm.generate(prompt)

        # 7. Return answer and sources
        sources = [
            {
                "document_id": result["document_id"],
                "filename": result["filename"],
                "page_number": result["page_number"],
                "score": result["score"],
                "text": result["text"]
            }
            for result in results
        ]

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }
