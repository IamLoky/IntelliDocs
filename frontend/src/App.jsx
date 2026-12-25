import { useEffect, useRef, useState } from "react";

import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";

import {
    getDocuments,
    uploadDocument,
    deleteDocument,
    sendMessage
} from "./services/api";


function App() {
    const [documents, setDocuments] = useState([]);
    const [selectedDocument, setSelectedDocument] = useState(null);
    const [messages, setMessages] = useState([]);
    const [error, setError] = useState("");
    const [uploading, setUploading] = useState(false);
    const [chatLoading, setChatLoading] = useState(false);

    const fileInputRef = useRef(null);


    async function loadDocuments() {
        try {
            const data = await getDocuments();
            setDocuments(data.documents);
        } catch (err) {
            setError(err.message);
        }
    }


    useEffect(() => {
        loadDocuments();
    }, []);


    function handleSelectDocument(documentId) {
        setSelectedDocument(documentId);
        setMessages([]);
    }


    async function handleUpload(event) {
        const file = event.target.files[0];

        if (!file) return;

        if (!file.name.toLowerCase().endsWith(".pdf")) {
            setError("Please select a PDF file.");
            event.target.value = "";
            return;
        }

        setUploading(true);
        setError("");

        try {
            const result = await uploadDocument(file);

            await loadDocuments();
            setSelectedDocument(result.document_id);
            setMessages([]);
        } catch (err) {
            setError(err.message);
        } finally {
            setUploading(false);
            event.target.value = "";
        }
    }


    async function handleDelete(documentId) {
        if (!window.confirm("Delete this document?")) return;

        try {
            await deleteDocument(documentId);

            if (selectedDocument === documentId) {
                setSelectedDocument(null);
                setMessages([]);
            }

            await loadDocuments();
        } catch (err) {
            setError(err.message);
        }
    }


    async function handleSend(question) {
        setMessages((previous) => [
            ...previous,
            {
                role: "user",
                content: question
            }
        ]);

        setChatLoading(true);
        setError("");

        try {
            const result = await sendMessage(
                question,
                selectedDocument
            );

            setMessages((previous) => [
                ...previous,
                {
                    role: "assistant",
                    content: result.answer,
                    sources: result.sources
                }
            ]);
        } catch (err) {
            setMessages((previous) => [
                ...previous,
                {
                    role: "assistant",
                    content: `Sorry, something went wrong: ${err.message}`
                }
            ]);
        } finally {
            setChatLoading(false);
        }
    }


    return (
        <div className="app-layout">

            <input
                type="file"
                accept=".pdf,application/pdf"
                ref={fileInputRef}
                onChange={handleUpload}
                hidden
            />

            <Sidebar
                documents={documents}
                selectedDocument={selectedDocument}
                onSelectDocument={handleSelectDocument}
                onUpload={() => fileInputRef.current.click()}
                onDelete={handleDelete}
            />

            <main className="main-content">

                <header className="topbar">
                    <h2>Document Assistant</h2>

                    <span className="status-indicator">
                        ● System Ready
                    </span>
                </header>

                {error && (
                    <p className="error-message">{error}</p>
                )}

                {uploading && (
                    <p className="upload-status">
                        Processing and indexing your PDF...
                    </p>
                )}

                <ChatWindow
                    messages={messages}
                    onSend={handleSend}
                    loading={chatLoading}
                    selectedDocument={selectedDocument}
                    documents={documents}
                />

            </main>
        </div>
    );
}

export default App;
