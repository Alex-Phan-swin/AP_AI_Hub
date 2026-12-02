"use client";

import { useState } from "react";

import Sidebar from "@/components/Sidebar";
import DashboardHeader from "@/components/DashboardHeader";
import TaskList from "@/components/TaskList";

import { Task } from "@/types/task";

export default function Home() {

    const [tasks, setTasks] = useState<Task[]>([
        {
            id: 1,
            title: "Learn React",
            description: "Understand React components and props",
            completed: false
        },
        {
            id: 2,
            title: "Learn TypeScript",
            description: "Practise interfaces and types",
            completed: false
        },
        {
            id: 3,
            title: "Learn Tailwind",
            description: "Build responsive layouts",
            completed: true
        }
    ]);

    function handleComplete(id: number) {

        setTasks((previousTasks) =>
            previousTasks.map((task) =>
                task.id === id
                    ? { ...task, completed: !task.completed }
                    : task
            )
        );

    }

    const completedTasks = tasks.filter(
        (task) => task.completed
    ).length;

    return (

        <div className="flex min-h-screen bg-slate-100">

            <Sidebar />

            <main className="flex-1 p-8">

                <DashboardHeader />

                <div className="grid grid-cols-2 gap-4 mb-8">

                    <div className="bg-white p-6 rounded-lg shadow-sm">
                        <p className="text-slate-500">
                            Total Tasks
                        </p>

                        <h2 className="text-3xl font-bold">
                            {tasks.length}
                        </h2>
                    </div>

                    <div className="bg-white p-6 rounded-lg shadow-sm">
                        <p className="text-slate-500">
                            Completed Tasks
                        </p>

                        <h2 className="text-3xl font-bold text-green-600">
                            {completedTasks}
                        </h2>
                    </div>

                </div>

                <TaskList
                    tasks={tasks}
                    onComplete={handleComplete}
                />

            </main>

        </div>

    );
}