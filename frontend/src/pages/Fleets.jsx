import { useEffect, useState } from "react";
import api from "../api/client";
import DataTable from "../components/DataTable";
import Modal from "../components/Modal";

const empty = { name: "", location: "", description: "" };

export default function Fleets() {
  const [fleets, setFleets] = useState([]);
  const [form, setForm] = useState(empty);
  const [editing, setEditing] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [error, setError] = useState("");

  const load = () => api.get("/fleets").then((res) => setFleets(res.data.data));
  useEffect(() => { load(); }, []);

  const openCreate = () => { setForm(empty); setEditing(null); setError(""); setShowModal(true); };
  const openEdit = (row) => { setForm(row); setEditing(row); setError(""); setShowModal(true); };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      if (editing) await api.put(`/fleets/${editing.id}`, form);
      else await api.post("/fleets", form);
      setShowModal(false);
      load();
    } catch (err) {
      setError(err.response?.data?.message || "Something went wrong");
    }
  };

  const handleDelete = async (row) => {
    if (!confirm(`Delete fleet "${row.name}"?`)) return;
    try {
      await api.delete(`/fleets/${row.id}`);
      load();
    } catch (err) {
      alert(err.response?.data?.message || "Delete failed");
    }
  };

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-xl font-semibold text-slate-800">Fleets</h1>
        <button onClick={openCreate} className="bg-slate-800 text-white px-4 py-2 rounded text-sm hover:bg-slate-700">
          + New Fleet
        </button>
      </div>
      <DataTable
        columns={[
          { key: "name", label: "Name" },
          { key: "location", label: "Location" },
          { key: "description", label: "Description" },
        ]}
        rows={fleets}
        onEdit={openEdit}
        onDelete={handleDelete}
      />
      {showModal && (
        <Modal title={editing ? "Edit Fleet" : "New Fleet"} onClose={() => setShowModal(false)}>
          <form onSubmit={handleSubmit} className="space-y-3">
            {error && <div className="bg-red-50 text-red-600 text-sm p-2 rounded">{error}</div>}
            <input placeholder="Name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input placeholder="Location" value={form.location} onChange={(e) => setForm({ ...form, location: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <textarea placeholder="Description" value={form.description || ""} onChange={(e) => setForm({ ...form, description: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" />
            <button type="submit" className="w-full bg-slate-800 text-white py-2 rounded text-sm hover:bg-slate-700">
              Save
            </button>
          </form>
        </Modal>
      )}
    </div>
  );
}
