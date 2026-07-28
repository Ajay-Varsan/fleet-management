import { useEffect, useState } from "react";
import api from "../api/client";
import DataTable from "../components/DataTable";
import Modal from "../components/Modal";

const empty = { fleet_id: "", vehicle_id: "", driver_id: "", source: "", destination: "", start_date: "", distance: 0 };
const STATUSES = ["Scheduled", "Ongoing", "Completed", "Cancelled"];

export default function Trips() {
  const [trips, setTrips] = useState([]);
  const [fleets, setFleets] = useState([]);
  const [vehicles, setVehicles] = useState([]);
  const [drivers, setDrivers] = useState([]);
  const [form, setForm] = useState(empty);
  const [editing, setEditing] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [statusFilter, setStatusFilter] = useState("");
  const [error, setError] = useState("");

  const load = (status) => api.get("/trips", { params: status ? { status } : {} }).then((res) => setTrips(res.data.data));
  useEffect(() => {
    load();
    api.get("/fleets").then((res) => setFleets(res.data.data));
    api.get("/vehicles").then((res) => setVehicles(res.data.data));
    api.get("/drivers").then((res) => setDrivers(res.data.data));
  }, []);

  const openCreate = () => { setForm(empty); setEditing(null); setError(""); setShowModal(true); };
  const openEdit = (row) => { setForm({ ...row, start_date: row.start_date?.slice(0, 16) }); setEditing(row); setError(""); setShowModal(true); };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      if (editing) await api.put(`/trips/${editing.id}`, { status: form.status });
      else await api.post("/trips", form);
      setShowModal(false);
      load(statusFilter);
    } catch (err) {
      setError(err.response?.data?.message || "Something went wrong");
    }
  };

  const handleDelete = async (row) => {
    if (!confirm(`Delete this trip (${row.source} → ${row.destination})?`)) return;
    try { await api.delete(`/trips/${row.id}`); load(statusFilter); }
    catch (err) { alert(err.response?.data?.message || "Delete failed"); }
  };

  const nameOf = (list, id) => list.find((x) => x.id === id)?.name || list.find((x) => x.id === id)?.registration_number || "—";

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-xl font-semibold text-slate-800">Trips</h1>
        <div className="flex gap-2">
          <select value={statusFilter} onChange={(e) => { setStatusFilter(e.target.value); load(e.target.value); }}
            className="border rounded px-3 py-2 text-sm">
            <option value="">All Statuses</option>
            {STATUSES.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
          <button onClick={openCreate} className="bg-slate-800 text-white px-4 py-2 rounded text-sm hover:bg-slate-700">
            + New Trip
          </button>
        </div>
      </div>
      <DataTable
        columns={[
          { key: "source", label: "Source" },
          { key: "destination", label: "Destination" },
          { key: "vehicle_id", label: "Vehicle", render: (r) => nameOf(vehicles, r.vehicle_id) },
          { key: "driver_id", label: "Driver", render: (r) => nameOf(drivers, r.driver_id) },
          { key: "distance", label: "Distance (km)" },
          { key: "status", label: "Status" },
        ]}
        rows={trips}
        onEdit={openEdit}
        onDelete={handleDelete}
      />
      {showModal && (
        <Modal title={editing ? "Update Trip Status" : "New Trip"} onClose={() => setShowModal(false)}>
          <form onSubmit={handleSubmit} className="space-y-3">
            {error && <div className="bg-red-50 text-red-600 text-sm p-2 rounded">{error}</div>}
            {!editing && (
              <>
                <select value={form.fleet_id} onChange={(e) => setForm({ ...form, fleet_id: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required>
                  <option value="">Select Fleet</option>
                  {fleets.map((f) => <option key={f.id} value={f.id}>{f.name}</option>)}
                </select>
                <select value={form.vehicle_id} onChange={(e) => setForm({ ...form, vehicle_id: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required>
                  <option value="">Select Vehicle</option>
                  {vehicles.filter((v) => v.fleet_id === form.fleet_id).map((v) => <option key={v.id} value={v.id}>{v.registration_number}</option>)}
                </select>
                <select value={form.driver_id} onChange={(e) => setForm({ ...form, driver_id: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required>
                  <option value="">Select Driver</option>
                  {drivers.map((d) => <option key={d.id} value={d.id}>{d.name}</option>)}
                </select>
                <input placeholder="Source" value={form.source} onChange={(e) => setForm({ ...form, source: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required />
                <input placeholder="Destination" value={form.destination} onChange={(e) => setForm({ ...form, destination: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required />
                <input type="datetime-local" value={form.start_date} onChange={(e) => setForm({ ...form, start_date: e.target.value })}
                  className="w-full border rounded px-3 py-2 text-sm" required />
                <input type="number" placeholder="Distance (km)" value={form.distance}
                  onChange={(e) => setForm({ ...form, distance: Number(e.target.value) })}
                  className="w-full border rounded px-3 py-2 text-sm" required />
              </>
            )}
            {editing && (
              <select value={form.status} onChange={(e) => setForm({ ...form, status: e.target.value })}
                className="w-full border rounded px-3 py-2 text-sm">
                {STATUSES.map((s) => <option key={s} value={s}>{s}</option>)}
              </select>
            )}
            <button type="submit" className="w-full bg-slate-800 text-white py-2 rounded text-sm hover:bg-slate-700">
              Save
            </button>
          </form>
        </Modal>
      )}
    </div>
  );
}
