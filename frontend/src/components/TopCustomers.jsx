import React from "react";

export default function TopCustomers({ customers }) {
  if (!customers || customers.length === 0) {
    return (
      <div className="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
        <h2 className="text-lg font-semibold text-slate-900 mb-4">Top Customers</h2>
        <p className="text-slate-500">No customer data available.</p>
      </div>
    );
  }

  const formatCurrency = (val) => {
    if (val == null) return "$0";
    return new Intl.NumberFormat("en-US", {
      style: "currency",
      currency: "USD",
      maximumFractionDigits: 0,
    }).format(val);
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
      <h2 className="text-lg font-semibold text-slate-900 mb-4">Top Customers by Deal Value</h2>
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-slate-200">
              <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Name</th>
              <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Company</th>
              <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Status</th>
              <th className="text-left px-4 py-3 text-sm font-semibold text-slate-500 uppercase tracking-wider">Deal Value</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {customers.map((c, idx) => (
              <tr key={idx} className="hover:bg-slate-50 transition-colors">
                <td className="px-4 py-3 text-slate-900">{c.name}</td>
                <td className="px-4 py-3 text-slate-600">{c.company}</td>
                <td className="px-4 py-3">
                  <span className="inline-flex px-2 py-1 rounded text-xs font-medium bg-slate-100 text-slate-700">
                    {c.status}
                  </span>
                </td>
                <td className="px-4 py-3 text-slate-900 font-medium">{formatCurrency(c.deal_value)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}