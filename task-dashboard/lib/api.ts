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