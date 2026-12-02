export default function Sidebar() {
    return (
        <aside className="w-64 min-h-screen bg-slate-900 text-white p-6">

            <h1 className="text-2xl font-bold mb-10">
                TaskFlow
            </h1>

            <nav className="space-y-4">

                <a href="/" className="block text-blue-400">
                    Dashboard
                </a>

                <a href="#" className="block text-slate-300">
                    My Tasks
                </a>

                <a href="#" className="block text-slate-300">
                    Settings
                </a>

            </nav>

        </aside>
    );
}