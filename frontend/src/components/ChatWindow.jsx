import { useState, useEffect, useRef } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function ChatWindow({
    messages,
    onSend,
    loading,
    selectedDocument,
    documents
}) {
    const [question, setQuestion] = useState("");
    const messagesEndRef = useRef(null);

    const selectedDoc = documents.find(
        (doc) => doc.document_id === selectedDocument
    );

    // Automatically scroll to the latest message.
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({
            behavior: "smooth"
        });
    }, [messages, loading]);

    function handleSubmit(event) {
        event.preventDefault();

        if (!question.trim() || loading) return;

        onSend(question.trim());
        setQuestion("");
    }

    return (
        <div className="chat-container">

            {/* Chat Header */}
            <div className="chat-header">
                <div className="chat-title">
                    <h2>
                        {selectedDoc
                            ? selectedDoc.filename
                            : "All Documents"}
                    </h2>

                    <p>
                        {selectedDoc
                            ? "Asking questions about this document"
                            : "Searching across all uploaded documents"}
                    </p>
                </div>

                <span className="chat-badge">
                    <span className="badge-dot"></span>
                    RAG Assistant
                </span>
            </div>

            {/* Messages */}
            <div className="chat-messages">

                {messages.length === 0 ? (
                    <div className="chat-empty">
                        <div className="welcome-icon">✦</div>

                        <h2>Ask your documents anything.</h2>

                        <p>
                            Your AI-powered document assistant is ready.
                            Ask questions and get answers grounded in
                            your uploaded documents, complete with
                            source references.
                        </p>

                        {documents.length > 0 && (
                            <div className="chat-hint">
                                <span>✧</span>
                                Start by asking a question about your PDF.
                            </div>
                        )}

                        {documents.length === 0 && (
                            <div className="chat-hint">
                                Upload a PDF to get started.
                            </div>
                        )}
                    </div>
                ) : (
                    messages.map((message, index) => (
                        <div
                            key={index}
                            className={`message ${
                                message.role === "user"
                                    ? "user-message"
                                    : "assistant-message"
                            }`}
                        >
                            <div className="message-label">
                                <span className="message-avatar">
                                    {message.role === "user"
                                        ? "U"
                                        : "I"}
                                </span>

                                {message.role === "user"
                                    ? "You"
                                    : "IntelliDocs"}
                            </div>

                            <div className="message-content">
                                {message.role === "assistant" ? (
                                    <ReactMarkdown remarkPlugins={[remarkGfm]}>
                                        {message.content}
                                    </ReactMarkdown>
                                ) : (
                                    message.content
                                )}
                            </div>

                            {/* Source Citations */}
                            {message.sources?.length > 0 && (
                                <div className="sources-section">

                                    <div className="sources-heading">
                                        <h4>Referenced Sources</h4>

                                        <span className="source-count">
                                            {message.sources.length}
                                        </span>
                                    </div>

                                    {message.sources.map((source, i) => (
                                        <details
                                            className="source-card"
                                            key={i}
                                        >
                                            <summary>
                                                <div className="source-info">
                                                    <span className="source-file-icon">
                                                        PDF
                                                    </span>

                                                    <span className="source-filename">
                                                        {source.filename}
                                                    </span>
                                                </div>

                                                <span className="source-page">
                                                    Page {source.page_number}
                                                </span>
                                            </summary>

                                            <div className="source-details">
                                                <p>{source.text}</p>

                                                {source.score != null &&
                                                    Number.isFinite(
                                                        Number(source.score)
                                                    ) && (
                                                        <small>
                                                            Relevance score:{" "}
                                                            {Number(
                                                                source.score
                                                            ).toFixed(4)}
                                                        </small>
                                                    )}
                                            </div>
                                        </details>
                                    ))}
                                </div>
                            )}
                        </div>
                    ))
                )}

                {/* Loading Indicator */}
                {loading && (
                    <div className="message assistant-message">
                        <div className="message-label">
                            <span className="message-avatar">I</span>
                            IntelliDocs
                        </div>

                        <div className="loading-indicator">
                            <span className="loading-dot"></span>
                            <span className="loading-dot"></span>
                            <span className="loading-dot"></span>

                            <span className="loading-text">
                                Searching your documents...
                            </span>
                        </div>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Chat Input */}
            <form
                className="chat-input-area"
                onSubmit={handleSubmit}
            >
                <input
                    type="text"
                    value={question}
                    onChange={(event) =>
                        setQuestion(event.target.value)
                    }
                    placeholder={
                        documents.length === 0
                            ? "Upload a PDF to start chatting..."
                            : "Ask a question about your documents..."
                    }
                    disabled={
                        loading || documents.length === 0
                    }
                />

                <button
                    type="submit"
                    disabled={
                        loading ||
                        !question.trim() ||
                        documents.length === 0
                    }
                >
                    Send <span>→</span>
                </button>
            </form>

        </div>
    );
}

export default ChatWindow;
