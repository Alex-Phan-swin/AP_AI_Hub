import { Domain } from "@/types/domain";

export const domains: Domain[] = [
    {
        id: "general",
        name: "General AI",
        description: "General conversations, research and assistance.",
        icon: "message-circle",
        color: "blue",
        tools: [
            "AI Chat",
            "Research Assistant",
            "Document Summariser"
        ]
    },
    {
        id: "coding",
        name: "Coding",
        description: "Generate code, debug errors and learn programming.",
        icon: "code",
        color: "purple",
        tools: [
            "Code Generator",
            "Code Debugger",
            "Code Explainer"
        ]
    },
    {
        id: "finance",
        name: "Finance",
        description: "Analyse financial information and documents.",
        icon: "chart-no-axes-combined",
        color: "green",
        tools: [
            "Financial Analyst",
            "Budget Assistant",
            "Financial Summariser"
        ]
    },
    {
        id: "healthcare",
        name: "Healthcare",
        description: "Understand healthcare information and documents.",
        icon: "heart-pulse",
        color: "pink",
        tools: [
            "Medical Document Summariser",
            "Health Information Assistant"
        ]
    },
    {
        id: "legal",
        name: "Legal",
        description: "Understand and summarise legal documents.",
        icon: "scale",
        color: "orange",
        tools: [
            "Legal Document Summariser",
            "Legal Research Assistant"
        ]
    }
];