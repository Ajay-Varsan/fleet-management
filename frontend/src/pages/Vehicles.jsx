import { useEffect, useState } from "react";
import api from "../api/client";
import DataTable from "../components/DataTable";
import Modal from "../components/Modal";

const empty = { registration_number: "", manufacturer: "", model: "", year: 2024, fuel_type: "Diesel", capacity: 1000, fleet_id: "" };
const FUEL_TYPES = ["Petrol", "Diesel", "Electric", "CNG", "Hybrid"];

export default function Vehicles() {
  const [vehicles, setVehicles] = useState([]);
  const [fleets, setFleets] = useState([]);
  const [form, setForm] = useState(empty);
  const [editing, setEditing] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [search, setSearch] = useState("");
  const [error, setError] = useState("");

  const load = (reg) => api.get("/vehicles", { params: reg ? { registration_number: reg } : {} }).then((res) => setVehicles(res.data.data));
  useEffect(() => { load(); api.get("/fleets").then((res) => setFleets(res.data.data)); }, []);

  const openCreate = () => { setForm(empty); setEditing(null); setError(""); setShowModal(true); };
  const openEdit = (row) => { setForm(row); setEditing(row); setError(""); setShowModal(true); };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      if (editing) await api.put(`/vehicles/${editing.id}`, form);
      else await api.post("/vehicles", form);
      setShowModal(false);
      load();
    } catch (err) {
      setError(err.response?.data?.message || "Something went wrong");
    }
  };

  const handleDelete = async (row) => {
    if (!confirm(`Delete vehicle "${row.registration_number}"?`)) return;
    try { await api.delete(`/vehicles/${row.id}`); load(); }
    catch (err) { alert(err.response?.data?.message || "Delete failed"); }
  };

  const fleetName = (id) => fleets.find((f) => f.id === id)?.name || "—";

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-xl font-semibold text-slate-800">Vehicles</h1>
        <div className="flex gap-2">
          <input placeholder="Search registration..." value={search} onChange={(e) => setSearch(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && load(search)}
            className="border rounded px-3 py-2 text-sm" />
          <button onClick={openCreate} className="bg-slate-800 text-white px-4 py-2 rounded text-sm hover:bg-slate-700">
            + New Vehicle
          </button>
        </div>
      </div>
      <DataTable
        columns={[
          { key: "registration_number", label: "Reg. No." },
          { key: "manufacturer", label: "Manufacturer" },
          { key: "model", label: "Model" },
          { key: "fuel_type", label: "Fuel" },
          { key: "status", label: "Status" },
          { key: "fleet_id", label: "Fleet", render: (r) => fleetName(r.fleet_id) },
        ]}
        rows={vehicles}
        onEdit={openEdit}
        onDelete={handleDelete}
      />
      {showModal && (
        <Modal title={editing ? "Edit Vehicle" : "New Vehicle"} onClose={() => setShowModal(false)}>
          <form onSubmit={handleSubmit} className="space-y-3">
            {error && <div className="bg-red-50 text-red-600 text-sm p-2 rounded">{error}</div>}
            <input placeholder="Registration Number" value={form.registration_number}
              onChange={(e) => setForm({ ...form, registration_number: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input placeholder="Manufacturer" value={form.manufacturer}
              onChange={(e) => setForm({ ...form, manufacturer: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input placeholder="Model" value={form.model}
              onChange={(e) => setForm({ ...form, model: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input type="number" placeholder="Year" value={form.year}
              onChange={(e) => setForm({ ...form, year: Number(e.target.value) })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <select value={form.fuel_type} onChange={(e) => setForm({ ...form, fuel_type: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm">
              {FUEL_TYPES.map((f) => <option key={f} value={f}>{f}</option>)}
            </select>
            <input type="number" placeholder="Capacity (kg)" value={form.capacity}
              onChange={(e) => setForm({ ...form, capacity: Number(e.target.value) })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <select value={form.fleet_id} onChange={(e) => setForm({ ...form, fleet_id: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required>
              <option value="">Select Fleet</option>
              {fleets.map((f) => <option key={f.id} value={f.id}>{f.name}</option>)}
            </select>
            <button type="submit" className="w-full bg-slate-800 text-white py-2 rounded text-sm hover:bg-slate-700">
              Save
            </button>
          </form>
        </Modal>
      )}
    </div>
  );
}
