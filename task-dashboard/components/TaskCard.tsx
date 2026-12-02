import {Task} from "@/types/task"

interface TaskCardProps {
    task: Task;
    onComplete: (id: number) => void;
}

export default function TaskCard({task,onComplete}: TaskCardProps) {
    return (
        <div className="bg-white p-4 rounded-lg shadow-sm border mb-3">

            <div className="flex justify-between items-center">

                <div>
                    <h3 className="font-semibold text-slate-800">
                        {task.title}
                    </h3>

                    <p className="text-sm text-slate-500">
                        {task.description}
                    </p>
                </div>

                <button
                    onClick={() => onComplete(task.id)}
                    className="bg-blue-600 text-white px-3 py-2 rounded-lg hover:bg-blue-700"
                >
                    {task.completed ? "Completed" : "Complete"}
                </button>

            </div>

        </div>
    );

}