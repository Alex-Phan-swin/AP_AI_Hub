import { domains } from "@/data/domains";
import { notFound } from "next/navigation";
import Link from "next/link";
import MainLayout from "@/components/layout/MainLayout";
import { Suspense } from "react";

interface PageProps {
    params: Promise<{
        domain: string;
    }>;
}

export default function DomainPage({ params }: PageProps) {
    return (
        <MainLayout>
            <Suspense
                fallback={
                    <main
                        className="min-h-screen bg-slate-50 p-8"
                        aria-busy="true"
                    >
                        Loading domain...
                    </main>
                }
            >
                <DomainContent params={params} />
            </Suspense>
        </MainLayout>
    );
}

async function DomainContent({ params }: PageProps) {
    const { domain: domainId } = await params;

    const domain = domains.find(
        (item) => item.id === domainId
    );

    if (!domain) {
        notFound();
    }

    return (

        <main className="min-h-screen bg-slate-50 p-8">

            <div className="max-w-5xl mx-auto">

                <Link
                    href="/"
                    className="text-blue-600 hover:underline"
                >
                    ← Back to AI Hub
                </Link>

                <div className="mt-8 mb-10">

                    <h1 className="text-3xl font-bold">
                        {domain.name}
                    </h1>

                    <p className="text-gray-500 mt-2">
                        {domain.description}
                    </p>

                </div>

                <h2 className="text-xl font-bold mb-5">
                    Available AI Tools
                </h2>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-5">

                    {domain.tools.map((tool) => (

                        <div
                            key={tool}
                            className="bg-white border rounded-xl p-6"
                        >

                            <h3 className="font-semibold text-lg">
                                {tool}
                            </h3>

                            <p className="text-gray-500 text-sm mt-2">
                                Access your specialised AI assistant.
                            </p>

                            <button className="mt-5 bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700">
                                Open Tool
                            </button>

                        </div>

                    ))}

                </div>

            </div>

        </main>
    );
}