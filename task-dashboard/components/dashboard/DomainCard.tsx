import Link from "next/link";
import { Domain } from "@/types/domain";
import {
    MessageCircle,
    Code,
    ChartNoAxesCombined,
    HeartPulse,
    Scale
} from "lucide-react";

interface DomainCardProps {
    domain: Domain;
}

const icons = {
    "message-circle": MessageCircle,
    code: Code,
    "chart-no-axes-combined": ChartNoAxesCombined,
    "heart-pulse": HeartPulse,
    scale: Scale
};

export default function DomainCard({
    domain
}: DomainCardProps) {

    const Icon = icons[domain.icon as keyof typeof icons];

    return (
        <Link href={`/domains/${domain.id}`}>

            <div className="bg-white border rounded-xl p-6 hover:shadow-lg hover:-translate-y-1 transition cursor-pointer">

                <div className="mb-4">
                    <Icon size={30} />
                </div>

                <h2 className="font-bold text-lg mb-2">
                    {domain.name}
                </h2>

                <p className="text-gray-500 text-sm mb-4">
                    {domain.description}
                </p>

                <p className="text-blue-600 text-sm font-medium">
                    Explore tools →
                </p>

            </div>

        </Link>
    );
}