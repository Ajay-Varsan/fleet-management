import { useEffect, useState } from "react";
import api from "../api/client";

const CARDS = [
  { key: "total_fleets", label: "Total Fleets" },
  { key: "total_vehicles", label: "Total Vehicles" },
  { key: "total_drivers", label: "Total Drivers" },
  { key: "available_vehicles", label: "Available Vehicles" },
  { key: "ongoing_trips", label: "Ongoing Trips" },
  { key: "completed_trips", label: "Completed Trips" },
];

export default function Dashboard() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    api.get("/dashboard/stats").then((res) => setStats(res.data.data));
  }, []);

  return (
    <div>
      <h1 className="text-xl font-semibold mb-4 text-slate-800">Dashboard</h1>
      <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
        {CARDS.map((c) => (
          <div key={c.key} className="bg-white p-5 rounded-lg shadow">
            <p className="text-gray-500 text-sm">{c.label}</p>
            <p className="text-3xl font-bold text-slate-800 mt-1">{stats ? stats[c.key] : "—"}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
