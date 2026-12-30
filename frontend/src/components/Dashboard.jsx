import React, { useState, useEffect } from "react";
import { getAnalyticsOverview } from "../services/api";
import StatsCards from "./StatsCards";
import StatusChart from "./Charts";
import TopCustomers from "./TopCustomers";

export default function Dashboard() {
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      const res = await getAnalyticsOverview();
      setAnalytics(res.data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="flex justify-center items-center h-64">Loading...</div>;
  if (error) return <div className="flex justify-center items-center h-64 text-red-500">Error: {error}</div>;

  return (
    <div className="space-y-8">
      <header>
        <h1 className="text-3xl font-bold text-slate-900">AI Customer Intelligence</h1>
        <p className="text-slate-500 mt-1">Dashboard overview of your customer base</p>
      </header>

      <StatsCards analytics={analytics} />

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
          <h2 className="text-lg font-semibold text-slate-900 mb-4">Status Breakdown</h2>
          <StatusChart data={analytics.status_breakdown} />
        </div>
        <div className="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
          <h2 className="text-lg font-semibold text-slate-900 mb-4">Industry Breakdown</h2>
          <StatusChart data={analytics.industry_breakdown} />
        </div>
      </div>

      <TopCustomers customers={analytics.top_customers} />
    </div>
  );
}