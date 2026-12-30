import React from "react";

export default function StatsCards({ analytics }) {
  const formatCurrency = (val) => {
    if (val == null) return "$0";
    return new Intl.NumberFormat("en-US", {
      style: "currency",
      currency: "USD",
      maximumFractionDigits: 0,
    }).format(val);
  };

  const cards = [
    { label: "Total Customers", value: analytics.total_customers, icon: "👥" },
    { label: "Interested", value: analytics.status_breakdown["Qualified"] || 0, icon: "🎯" },
    { label: "Converted", value: analytics.status_breakdown["Won"] || 0, icon: "✅" },
    { label: "Total Deal Value", value: formatCurrency(analytics.total_deal_value), icon: "💰" },
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      {cards.map((c) => (
        <div key={c.label} className="bg-white rounded-xl shadow-sm border border-slate-200 p-6 hover:shadow-md transition-shadow">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-slate-500 font-medium">{c.label}</p>
              <p className="text-3xl font-bold text-slate-900 mt-1">{c.value}</p>
            </div>
            <div className="text-3xl">{c.icon}</div>
          </div>
        </div>
      ))}
    </div>
  );
}