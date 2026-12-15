const API_URL = process.env.NEXT_PUBLIC_API_URL;


// Check backend connection
export async function checkBackend() {

    const response = await fetch(`${API_URL}/health`);

    if (!response.ok) {
        throw new Error("Backend connection failed");
    }

    return response.json();
}


// Execute mathematical operation
export async function executeMath(expression: string) {

    const response = await fetch(`${API_URL}/api/runs/math`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            expression: expression
        })

    });

    if (!response.ok) {

        const error = await response.json();

        throw new Error(
            error.detail || "Mathematical execution failed"
        );
    }

    return response.json();
}


// Retrieve execution history
export async function getExecutionHistory() {

    const response = await fetch(`${API_URL}/api/runs/`);

    if (!response.ok) {
        throw new Error("Could not retrieve execution history");
    }

    return response.json();
}


// RAG chatbot types

export interface Source {
    document_id: string;
    document_name: string;
    chunk_id: string;
    page_number: number | null;
    score: number;
    excerpt: string;
}

export interface ChatResponse {
    conversation_id: string;
    answer: string;
    sources: Source[];
}

export interface ChatMessage {
    id?: string;
    role: "user" | "assistant";
    content: string;
    sources?: Source[];
}

export interface RAGDocument {
    id: string;
    name: string;
    status: string;
    created_at: string;
}


// Send chatbot question

export async function sendChatMessage(
    question: string,
    conversationId?: string
): Promise<ChatResponse> {

    const response = await fetch(`${API_URL}/api/rag/chat`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            question,
            conversation_id: conversationId || null
        })

    });

    if (!response.ok) {

        const error = await response.json();

        throw new Error(
            error.detail || "Failed to send message"
        );
    }

    return response.json();
}


// Upload document

export async function uploadRAGDocument(file: File) {

    const formData = new FormData();

    formData.append("file", file);

    const response = await fetch(
        `${API_URL}/api/rag/documents/upload`,
        {
            method: "POST",
            body: formData
        }
    );

    if (!response.ok) {

        const error = await response.json();

        throw new Error(
            error.detail || "Document upload failed"
        );
    }

    return response.json();
}


// Retrieve uploaded documents

export async function getRAGDocuments(): Promise<RAGDocument[]> {

    const response = await fetch(
        `${API_URL}/api/rag/documents`
    );

    if (!response.ok) {
        throw new Error("Could not retrieve documents");
    }

    return response.json();
}


// Retrieve conversation history

export async function getChatHistory(
    conversationId: string
) {

    const response = await fetch(
        `${API_URL}/api/rag/conversations/${conversationId}`
    );

    if (!response.ok) {
        throw new Error("Could not retrieve conversation");
    }

    return response.json();
}

