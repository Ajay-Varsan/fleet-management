import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Login() {
  const [email, setEmail] = useState("admin@fleettrack.com");
  const [password, setPassword] = useState("Admin@123");
  const [error, setError] = useState("");
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      await login(email, password);
      navigate("/dashboard");
    } catch (err) {
      setError(err.response?.data?.message || "Login failed");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded-lg shadow-md w-full max-w-sm">
        <h1 className="text-2xl font-bold mb-1 text-slate-800">FleetTrack</h1>
        <p className="text-gray-500 text-sm mb-6">Sign in to manage your fleet</p>
        {error && <div className="bg-red-50 text-red-600 text-sm p-2 rounded mb-4">{error}</div>}
        <label className="block text-sm mb-1 text-gray-600">Email</label>
        <input
          type="email" value={email} onChange={(e) => setEmail(e.target.value)}
          className="w-full border rounded px-3 py-2 mb-4 text-sm" required
        />
        <label className="block text-sm mb-1 text-gray-600">Password</label>
        <input
          type="password" value={password} onChange={(e) => setPassword(e.target.value)}
          className="w-full border rounded px-3 py-2 mb-6 text-sm" required
        />
        <button type="submit" className="w-full bg-slate-800 text-white py-2 rounded hover:bg-slate-700">
          Sign In
        </button>
        <p className="text-xs text-gray-400 mt-4">Seed login: admin@fleettrack.com / Admin@123</p>
      </form>
    </div>
  );
}
