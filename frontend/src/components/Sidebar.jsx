function Sidebar({
    documents,
    selectedDocument,
    onSelectDocument,
    onUpload,
    onDelete
}) {
    return (
        <aside className="sidebar">

            {/* Brand */}
            <div className="brand">
                <div className="brand-icon">I</div>
                <div>
                    <h2>IntelliDocs</h2>
                    <span style={{
                        fontSize: "11px",
                        color: "#94a3b8"
                    }}>
                        Your AI knowledge assistant
                    </span>
                </div>
            </div>

            {/* Upload */}
            <button className="upload-button" onClick={onUpload}>
                <span style={{ fontSize: "17px" }}>+</span>
                Upload PDF
            </button>

            {/* Document List */}
            <div className="sidebar-section">

                <div style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                    marginBottom: "15px"
                }}>
                    <h3>YOUR DOCUMENTS</h3>

                    <span style={{
                        fontSize: "11px",
                        color: "#94a3b8",
                        background: "#f1f5f9",
                        padding: "4px 8px",
                        borderRadius: "12px"
                    }}>
                        {documents.length}
                    </span>
                </div>

                {documents.length === 0 ? (
                    <div className="empty-documents">
                        <div style={{
                            fontSize: "25px",
                            marginBottom: "10px"
                        }}>
                            📄
                        </div>

                        <p>No documents yet.</p>

                        <p style={{
                            fontSize: "11px",
                            marginTop: "5px"
                        }}>
                            Upload a PDF to start exploring your documents.
                        </p>
                    </div>
                ) : (
                    documents.map((doc) => {
                        const isSelected =
                            selectedDocument === doc.document_id;

                        return (
                            <div
                                key={doc.document_id}
                                className={`document-item ${
                                    isSelected ? "active" : ""
                                }`}
                                title={doc.filename}
                            >
                                <button
                                    className="document-select"
                                    onClick={() =>
                                        onSelectDocument(doc.document_id)
                                    }
                                    aria-pressed={isSelected}
                                >
                                    <span className="pdf-icon">
                                        PDF
                                    </span>

                                    <span className="document-name">
                                        {doc.filename}
                                    </span>
                                </button>

                                <button
                                    className="delete-button"
                                    onClick={() =>
                                        onDelete(doc.document_id)
                                    }
                                    title={`Delete ${doc.filename}`}
                                    aria-label={`Delete ${doc.filename}`}
                                >
                                    ×
                                </button>
                            </div>
                        );
                    })
                )}
            </div>

            {/* Footer */}
            <div className="sidebar-footer">
                <div style={{
                    fontWeight: "600",
                    color: "#64748b",
                    marginBottom: "5px"
                }}>
                    IntelliDocs
                </div>

                AI-powered document intelligence
            </div>

        </aside>
    );
}

export default Sidebar;
