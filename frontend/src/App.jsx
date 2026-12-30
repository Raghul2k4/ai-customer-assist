import React, { useState, useEffect } from "react";
import Dashboard from "./components/Dashboard";
import AIAssistant from "./components/AIAssistant";
import { getPriorities } from "./services/api";

export default function App() {
  const [view, setView] = useState("dashboard");
  const [priorities, setPriorities] = useState([]);

  useEffect(() => {
    if (view === "priorities") {
      loadPriorities();
    }
  }, [view]);

  const loadPriorities = async () => {
    try {
      const res = await getPriorities();
      setPriorities(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const getPriorityColor = (p) => {
    if (p === "High") return "bg-red-100 text-red-800";
    if (p === "Medium") return "bg-yellow-100 text-yellow-800";
    return "bg-green-100 text-green-800";
  };

  return (
    <div className="min-h-screen bg-slate-50">
      <nav className="bg-slate-900 text-white px-6 py-4 flex justify-between items-center shadow-lg">
        <div className="text-xl font-bold tracking-tight">AI Customer Intelligence</div>
        <div className="flex gap-2">
          <button
            onClick={() => setView("dashboard")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              view === "dashboard"
                ? "bg-slate-700 text-white"
                : "text-slate-300 hover:bg-slate-800 hover:text-white"
            }`}
          >
            Dashboard
          </button>
          <button
            onClick={() => setView("priorities")}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              view === "priorities"
                ? "bg-slate-700 text-white"
                : "text-slate-300 hover:bg-slate-800 hover:text-white"
            }`}
          >
            Priorities
          </button>
        </div>
      </nav>

      <main className="container mx-auto px-4 py-8">
        {view === "dashboard" && <Dashboard />}
        {view === "priorities" && (
          <div className="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
            <h2 className="text-2xl font-bold text-slate-900 mb-2">Customer Priorities</h2>
            <p className="text-slate-600 mb-6">
              Priority scoring based on deal value, status, and contact recency.
            </p>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-slate-200">
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Name</th>
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Company</th>
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Status</th>
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Deal Value</th>
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Score</th>
                    <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Priority</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {priorities.map((p) => (
                    <tr key={p._id} className="hover:bg-slate-50 transition-colors">
                      <td className="px-4 py-3 text-slate-900">{p.name}</td>
                      <td className="px-4 py-3 text-slate-600">{p.company}</td>
                      <td className="px-4 py-3 text-slate-600">{p.status}</td>
                      <td className="px-4 py-3 text-slate-900 font-medium">${p.deal_value?.toLocaleString()}</td>
                      <td className="px-4 py-3 text-slate-900 font-medium">{p.score}</td>
                      <td className="px-4 py-3">
                        <span className={`inline-flex px-3 py-1 rounded-full text-xs font-semibold ${getPriorityColor(p.priority)}`}>
                          {p.priority}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        <AIAssistant />
      </main>
    </div>
  );
}