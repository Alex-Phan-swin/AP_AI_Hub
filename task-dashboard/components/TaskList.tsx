import {Task} from "@/types/task";
import TaskCard from "./TaskCard";

interface TaskListProps {
    tasks: Task[];
    onComplete: (id: number) => void;
}

export default function TaskList({tasks, onComplete}: TaskListProps) {
    return (
        <div>

            <h2 className="text-xl font-bold mb-4">
                My Tasks
            </h2>

            {tasks.map((task) => (
                <TaskCard
                    key={task.id}
                    task={task}
                    onComplete={onComplete}
                />
            ))}

        </div>
    );
}