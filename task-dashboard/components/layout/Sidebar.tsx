import Link from "next/link";

export default function Sidebar() {

    return (

        <aside className="w-64 min-h-screen bg-slate-900 text-white p-6">

            <Link href="/">
                <h1 className="text-2xl font-bold mb-10">
                    AI Hub
                </h1>
            </Link>

            <nav className="space-y-5">

                <Link href="/" className="block hover:text-blue-400">
                    Dashboard
                </Link>

                <Link href="/domains/general" className="block hover:text-blue-400">
                    General AI
                </Link>

                <Link href="/domains/coding" className="block hover:text-blue-400">
                    Coding
                </Link>

                <Link href="/domains/finance" className="block hover:text-blue-400">
                    Finance
                </Link>

                <Link href="/domains/healthcare" className="block hover:text-blue-400">
                    Healthcare
                </Link>

                <Link href="/domains/legal" className="block hover:text-blue-400">
                    Legal
                </Link>

            </nav>

        </aside>

    );
}