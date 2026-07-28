import { useEffect, useState } from "react";
import api from "../api/client";
import DataTable from "../components/DataTable";
import Modal from "../components/Modal";

const empty = { name: "", phone: "", license_number: "", years_of_experience: 0 };

export default function Drivers() {
  const [drivers, setDrivers] = useState([]);
  const [form, setForm] = useState(empty);
  const [editing, setEditing] = useState(null);
  const [showModal, setShowModal] = useState(false);
  const [search, setSearch] = useState("");
  const [error, setError] = useState("");

  const load = (name) => api.get("/drivers", { params: name ? { name } : {} }).then((res) => setDrivers(res.data.data));
  useEffect(() => { load(); }, []);

  const openCreate = () => { setForm(empty); setEditing(null); setError(""); setShowModal(true); };
  const openEdit = (row) => { setForm(row); setEditing(row); setError(""); setShowModal(true); };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      if (editing) await api.put(`/drivers/${editing.id}`, form);
      else await api.post("/drivers", form);
      setShowModal(false);
      load();
    } catch (err) {
      setError(err.response?.data?.message || "Something went wrong");
    }
  };

  const handleDelete = async (row) => {
    if (!confirm(`Delete driver "${row.name}"?`)) return;
    try { await api.delete(`/drivers/${row.id}`); load(); }
    catch (err) { alert(err.response?.data?.message || "Delete failed"); }
  };

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-xl font-semibold text-slate-800">Drivers</h1>
        <div className="flex gap-2">
          <input placeholder="Search name..." value={search} onChange={(e) => setSearch(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && load(search)}
            className="border rounded px-3 py-2 text-sm" />
          <button onClick={openCreate} className="bg-slate-800 text-white px-4 py-2 rounded text-sm hover:bg-slate-700">
            + New Driver
          </button>
        </div>
      </div>
      <DataTable
        columns={[
          { key: "name", label: "Name" },
          { key: "phone", label: "Phone" },
          { key: "license_number", label: "License No." },
          { key: "years_of_experience", label: "Experience (yrs)" },
          { key: "status", label: "Status" },
        ]}
        rows={drivers}
        onEdit={openEdit}
        onDelete={handleDelete}
      />
      {showModal && (
        <Modal title={editing ? "Edit Driver" : "New Driver"} onClose={() => setShowModal(false)}>
          <form onSubmit={handleSubmit} className="space-y-3">
            {error && <div className="bg-red-50 text-red-600 text-sm p-2 rounded">{error}</div>}
            <input placeholder="Name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input placeholder="Phone" value={form.phone} onChange={(e) => setForm({ ...form, phone: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input placeholder="License Number" value={form.license_number}
              onChange={(e) => setForm({ ...form, license_number: e.target.value })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <input type="number" placeholder="Years of Experience" value={form.years_of_experience}
              onChange={(e) => setForm({ ...form, years_of_experience: Number(e.target.value) })}
              className="w-full border rounded px-3 py-2 text-sm" required />
            <button type="submit" className="w-full bg-slate-800 text-white py-2 rounded text-sm hover:bg-slate-700">
              Save
            </button>
          </form>
        </Modal>
      )}
    </div>
  );
}
