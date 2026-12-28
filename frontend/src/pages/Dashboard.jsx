import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import { PageHeader, StatCard } from "../components/common/CommonComponents";

export default function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api
      .getDashboardSummary()
      .then(setSummary)
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div>
      <PageHeader title="Dashboard" subtitle="Live overview of your boutique operations" />
      {error && <p className="text-sm text-rose-600 mb-4">{error}</p>}

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
        <StatCard label="Revenue" value={summary ? `₹${summary.total_revenue.toFixed(2)}` : "..."} />
        <StatCard label="Orders" value={summary ? summary.total_orders : "..."} />
        <StatCard label="Products" value={summary ? summary.total_products : "..."} />
        <StatCard label="Customers" value={summary ? summary.total_customers : "..."} />
        <StatCard label="Low Stock Alerts" value={summary ? summary.low_stock_count : "..."} />
      </div>
    </div>
  );
}
