const API_BASE_URL = "http://127.0.0.1:8000";

export async function getDocuments() {
    const response = await fetch(`${API_BASE_URL}/documents/`);

    if (!response.ok) {
        throw new Error("Failed to fetch documents");
    }

    return response.json();
}

export async function uploadDocument(file) {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(
        `${API_BASE_URL}/documents/upload`,
        {
            method: "POST",
            body: formData
        }
    );

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Upload failed");
    }

    return response.json();
}

export async function sendMessage(question, documentId = null) {
    const response = await fetch(`${API_BASE_URL}/chat/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            question,
            document_id: documentId
        })
    });

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Failed to get an answer");
    }

    return response.json();
}

export async function deleteDocument(documentId) {
    const response = await fetch(
        `${API_BASE_URL}/documents/${documentId}`,
        {
            method: "DELETE"
        }
    );

    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Deletion failed");
    }

    return response.json();
}
