
"use client";

import { useEffect, useState } from "react";
import { Send, Upload, FileText, Bot, User, Loader2, BookOpen, MessageSquare } from "lucide-react";
import {
    sendChatMessage,
    uploadRAGDocument,
    getRAGDocuments,
    getChatHistory,
    type ChatMessage,
    type RAGDocument
} from "@/lib/api";

export default function ChatPage() {
    const [messages, setMessages] = useState<ChatMessage[]>([]);
    const [question, setQuestion] = useState("");
    const [conversationId, setConversationId] = useState<string>();
    const [documents, setDocuments] = useState<RAGDocument[]>([]);
    const [loading, setLoading] = useState(false);
    const [uploading, setUploading] = useState(false);
    const [error, setError] = useState("");

    // Load uploaded documents
    async function loadDocuments() {
        try {
            const result = await getRAGDocuments();
            setDocuments(result);
        } catch (err) {
            console.error(err);
        }
    }

    // Restore previous conversation
    useEffect(() => {
        async function initialiseChat() {
            await loadDocuments();

            const savedId = localStorage.getItem("ai-hub-conversation-id");
            if (!savedId) return;

            try {
                const history = await getChatHistory(savedId);
                setConversationId(savedId);
                setMessages(history.messages);
            } catch (error) {
                console.error("Could not restore conversation", error);
                localStorage.removeItem("ai-hub-conversation-id");
            }
        }

        initialiseChat();
    }, []);

    // Send chatbot message
    async function handleSendMessage() {
        if (!question.trim() || loading) return;

        const userQuestion = question.trim();
        setQuestion("");
        setError("");
        setMessages(previous => [...previous, { role: "user", content: userQuestion }]);
        setLoading(true);

        try {
            const response = await sendChatMessage(userQuestion, conversationId);
            setConversationId(response.conversation_id);
            localStorage.setItem("ai-hub-conversation-id", response.conversation_id);

            setMessages(previous => [...previous, {
                role: "assistant",
                content: response.answer,
                sources: response.sources
            }]);
        } catch (err) {
            setError(err instanceof Error ? err.message : "Something went wrong");
        } finally {
            setLoading(false);
        }
    }

    // Upload a document
    async function handleUpload(event: React.ChangeEvent<HTMLInputElement>) {
        const file = event.target.files?.[0];
        if (!file) return;

        setUploading(true);
        setError("");

        try {
            await uploadRAGDocument(file);
            await loadDocuments();
        } catch (err) {
            setError(err instanceof Error ? err.message : "Upload failed");
        } finally {
            setUploading(false);
            event.target.value = "";
        }
    }

    // Start a new conversation
    function newConversation() {
        setMessages([]);
        setConversationId(undefined);
        setQuestion("");
        setError("");
        localStorage.removeItem("ai-hub-conversation-id");
    }

    return (
        <div className="min-h-screen bg-slate-50 p-4 md:p-8">
            <div className="max-w-7xl mx-auto">
                {/* Header */}
                <div className="mb-6 flex justify-between items-center">
                    <div>
                        <h1 className="text-3xl font-bold text-slate-900">AI Knowledge Assistant</h1>
                        <p className="text-slate-500 mt-2">Ask questions about your uploaded documents.</p>
                    </div>
                    <button onClick={newConversation} className="px-4 py-2 bg-white border rounded-lg hover:bg-slate-100">
                        New Chat
                    </button>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
                    {/* Main Chat */}
                    <div className="lg:col-span-3 bg-white rounded-xl border flex flex-col min-h-[650px]">
                        {/* Chat Header */}
                        <div className="p-4 border-b flex items-center gap-3">
                            <Bot className="text-blue-600" />
                            <div>
                                <h2 className="font-semibold">RAG Assistant</h2>
                                <p className="text-xs text-slate-500">Powered by your documents</p>
                            </div>
                        </div>

                        {/* Messages */}
                        <div className="flex-1 p-5 space-y-5 overflow-y-auto">
                            {messages.length === 0 && (
                                <div className="text-center mt-24">
                                    <MessageSquare size={45} className="mx-auto text-slate-300 mb-4" />
                                    <h3 className="text-lg font-semibold">How can I help you?</h3>
                                    <p className="text-slate-500 text-sm mt-2">Upload documents and ask questions about them.</p>
                                </div>
                            )}

                            {messages.map((message, index) => (
                                <div key={index} className={`flex gap-3 ${message.role === "user" ? "justify-end" : "justify-start"}`}>
                                    {message.role === "assistant" && (
                                        <div className="bg-blue-100 p-2 rounded-full h-fit">
                                            <Bot size={18} className="text-blue-700" />
                                        </div>
                                    )}

                                    <div className={`max-w-[85%] rounded-xl p-4 ${message.role === "user" ? "bg-blue-600 text-white" : "bg-slate-100 text-slate-900"}`}>
                                        <p className="whitespace-pre-wrap text-sm">{message.content}</p>

                                        {/* Source References */}
                                        {message.sources?.length ? (
                                            <div className="mt-4 border-t border-slate-300 pt-3">
                                                <p className="text-xs font-semibold mb-2 flex items-center gap-2">
                                                    <BookOpen size={14} />
                                                    Sources used
                                                </p>

                                                {message.sources.map(source => (
                                                    <div key={source.chunk_id} className="bg-white rounded-lg p-3 mb-2 text-slate-700">
                                                        <p className="text-xs font-semibold">{source.document_name}</p>
                                                        <p className="text-xs text-slate-500 mt-1">
                                                            {source.page_number ? `Page ${source.page_number}` : "Document section"}
                                                            {" · "}
                                                            Similarity: {source.score.toFixed(2)}
                                                        </p>
                                                        <p className="text-xs mt-2">{source.excerpt}</p>
                                                    </div>
                                                ))}
                                            </div>
                                        ) : null}
                                    </div>

                                    {message.role === "user" && (
                                        <div className="bg-blue-600 p-2 rounded-full h-fit">
                                            <User size={18} className="text-white" />
                                        </div>
                                    )}
                                </div>
                            ))}

                            {/* Loading */}
                            {loading && (
                                <div className="flex items-center gap-2 text-slate-500">
                                    <Loader2 className="animate-spin" size={18} />
                                    <span className="text-sm">AI is thinking...</span>
                                </div>
                            )}
                        </div>

                        {/* Error */}
                        {error && <p className="px-5 text-sm text-red-600">{error}</p>}

                        {/* Input */}
                        <div className="p-4 border-t flex gap-3">
                            <input
                                value={question}
                                onChange={event => setQuestion(event.target.value)}
                                onKeyDown={event => {
                                    if (event.key === "Enter" && !event.shiftKey) {
                                        event.preventDefault();
                                        handleSendMessage();
                                    }
                                }}
                                placeholder="Ask a question about your documents..."
                                className="flex-1 border rounded-lg px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500"
                                disabled={loading}
                            />

                            <button
                                onClick={handleSendMessage}
                                disabled={loading || !question.trim()}
                                className="bg-blue-600 text-white px-5 rounded-lg hover:bg-blue-700 disabled:opacity-50"
                            >
                                <Send size={18} />
                            </button>
                        </div>
                    </div>

                    {/* Document Sidebar */}
                    <div className="bg-white rounded-xl border p-5 h-fit">
                        <h2 className="font-semibold flex items-center gap-2 mb-4">
                            <FileText size={18} />
                            Knowledge Base
                        </h2>

                        {/* Upload */}
                        <label className="border-2 border-dashed rounded-xl p-5 flex flex-col items-center cursor-pointer hover:bg-slate-50">
                            <Upload size={25} className="text-blue-600 mb-2" />
                            <span className="text-sm font-medium">{uploading ? "Uploading..." : "Upload document"}</span>
                            <span className="text-xs text-slate-500 mt-1">PDF, DOCX or TXT</span>

                            <input
                                type="file"
                                accept=".pdf,.docx,.txt"
                                className="hidden"
                                onChange={handleUpload}
                                disabled={uploading}
                            />
                        </label>

                        {/* Document List */}
                        <div className="mt-6">
                            <h3 className="text-sm font-semibold mb-3">Uploaded Documents ({documents.length})</h3>

                            <div className="space-y-3">
                                {documents.map(document => (
                                    <div key={document.id} className="flex items-start gap-2">
                                        <FileText size={18} className="text-blue-600 mt-1" />
                                        <div className="min-w-0">
                                            <p className="text-sm font-medium break-all">{document.name}</p>
                                            <p className="text-xs text-slate-500">{document.status}</p>
                                        </div>
                                    </div>
                                ))}

                                {documents.length === 0 && (
                                    <p className="text-sm text-slate-400">No documents uploaded yet.</p>
                                )}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
