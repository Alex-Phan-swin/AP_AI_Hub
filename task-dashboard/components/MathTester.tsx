"use client";

import { useState } from "react";

import { executeMath } from "@/lib/api";


interface MathResult {
    run_id: number;
    domain: string;
    tool: string;
    status: string;
    result: {
        expression: string;
        result: string;
    };
}


export default function MathTester() {

    const [expression, setExpression] = useState("");

    const [result, setResult] = useState<MathResult | null>(null);

    const [loading, setLoading] = useState(false);

    const [error, setError] = useState("");


    async function handleSubmit() {

        if (!expression.trim()) {
            setError("Please enter a mathematical expression");
            return;
        }

        setLoading(true);

        setError("");

        setResult(null);

        try {

            const data = await executeMath(expression);

            setResult(data);

        } catch (err) {

            setError(
                err instanceof Error
                    ? err.message
                    : "Something went wrong"
            );

        } finally {

            setLoading(false);

        }
    }


    return (

        <div className="bg-white border rounded-xl p-6 shadow-sm">

            <h2 className="text-xl font-bold mb-2">
                Mathematical Calculator
            </h2>

            <p className="text-gray-500 text-sm mb-5">
                Test your connection to the Python backend.
            </p>


            <input

                type="text"

                value={expression}

                onChange={(e) => setExpression(e.target.value)}

                placeholder="Enter expression e.g. 10 + 20 * 5"

                className="w-full border rounded-lg p-3 mb-4"

            />


            <button

                onClick={handleSubmit}

                disabled={loading}

                className="bg-blue-600 text-white px-5 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50"

            >

                {loading ? "Processing..." : "Calculate"}

            </button>


            {error && (

                <p className="text-red-500 mt-4">
                    {error}
                </p>

            )}


            {result && (

                <div className="mt-5 bg-green-50 p-4 rounded-lg">

                    <h3 className="font-bold text-green-800">
                        Execution Successful
                    </h3>

                    <p className="mt-2 text-sm">
                        Expression: {result.result.expression}
                    </p>

                    <p className="text-lg font-bold mt-2">
                        Result: {result.result.result}
                    </p>

                    <p className="text-xs text-gray-500 mt-2">
                        Run ID: {result.run_id}
                    </p>

                </div>

            )}

        </div>

    );
}