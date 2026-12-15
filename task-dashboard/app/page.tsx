import DomainCard from "@/components/dashboard/DomainCard";
import MainLayout from "@/components/layout/MainLayout";
import { domains } from "@/data/domains";
import MathTester from "@/components/MathTester"
import Link from "next/link";

export default function Home() {

    return (

        <MainLayout>
        <main className="min-h-screen bg-slate-50 p-8">

            <div className="max-w-6xl mx-auto">

                {/* Header */}

                <div className="mb-10">

                    <h1 className="text-3xl font-bold text-slate-900">
                        Welcome to AI Hub
                    </h1>

                    <p className="text-slate-500 mt-2">
                        Your central workspace for AI-powered tools.
                    </p>

                </div>


                <Link
                    href="/chat"
                    className="inline-flex items-center gap-2 mt-5 bg-blue-600 text-white px-5 py-3 rounded-lg hover:bg-blue-700"
                >
                    Open AI Knowledge Assistant
                </Link>

                {/* Search */}

                <input
                    type="text"
                    placeholder="Search AI tools and domains..."
                    className="w-full p-4 border rounded-xl mb-10 bg-white"
                />

                {/* Domains */}

                <div className="mb-6">

                    <h2 className="text-xl font-bold mb-2">
                        Explore Domains
                    </h2>

                    <p className="text-gray-500">
                        Select a domain to explore its specialised AI tools.
                    </p>

                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">

                    {domains.map((domain) => (
                        <DomainCard
                            key={domain.id}
                            domain={domain}
                        />
                    ))}

                </div>

                <div className="mt-12"> 
                    <MathTester/>
                </div>

            </div>

        </main>
        </MainLayout>

    );
}