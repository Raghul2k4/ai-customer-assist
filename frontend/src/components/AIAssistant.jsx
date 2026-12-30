import React, { useState } from "react";
import { askAI } from "../services/api";

export default function AIAssistant() {
  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAsk = async () => {
    if (!question.trim()) return;
    setLoading(true);
    setError(null);
    setResponse(null);
    try {
      const res = await askAI(question);
      setResponse(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mt-8 bg-white rounded-xl shadow-sm border border-slate-200 p-6">
      <div className="flex items-center gap-3 mb-4">
        <span className="text-2xl">🤖</span>
        <h2 className="text-xl font-bold text-slate-900">AI Customer Assistant</h2>
      </div>
      <p className="text-slate-500 mb-4">Ask something about your customers</p>

      <div className="flex gap-3">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleAsk()}
          placeholder="Which customers should we contact first?"
          className="flex-1 px-4 py-3 border border-slate-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors"
          disabled={loading}
        />
        <button
          onClick={handleAsk}
          disabled={loading || !question.trim()}
          className="px-6 py-3 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:bg-slate-300 disabled:cursor-not-allowed transition-colors"
        >
          {loading ? "Thinking..." : "Ask"}
        </button>
      </div>

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
          {error}
        </div>
      )}

      {response && (
        <div className="mt-4 p-4 bg-slate-50 border border-slate-200 rounded-lg space-y-3">
          <p className="text-slate-800 whitespace-pre-wrap">{response.answer}</p>
          {response.key_points?.length > 0 && (
            <div>
              <p className="font-semibold text-slate-900">Key Points:</p>
              <ul className="list-disc list-inside space-y-1 mt-1 text-slate-700">
                {response.key_points.map((k, i) => (
                  <li key={i}>{k}</li>
                ))}
              </ul>
            </div>
          )}
          {response.recommendations?.length > 0 && (
            <div>
              <p className="font-semibold text-slate-900">Recommendations:</p>
              <ul className="list-disc list-inside space-y-1 mt-1 text-slate-700">
                {response.recommendations.map((r, i) => (
                  <li key={i}>{r}</li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}