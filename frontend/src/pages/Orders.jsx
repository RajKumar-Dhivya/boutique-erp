import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  PageHeader,
  StatusBadge,
} from "../components/common/CommonComponents";

export default function Orders() {
  const [orders, setOrders] = useState([]);

  const load = () => api.getOrders().then(setOrders).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleCancel(id) {
    await api.cancelOrder(id);
    load();
  }

  const columns = [
    { key: "order_no", label: "Order No" },
    { key: "channel", label: "Channel" },
    {
      key: "qty",
      label: "Total Qty",
      render: (r) => (r.items || []).reduce((sum, item) => sum + (item.qty || 0), 0),
    },
    { key: "status", label: "Status", render: (r) => <StatusBadge status={r.status} /> },
    { key: "grand_total", label: "Total", render: (r) => `₹${r.grand_total}` },
    {
      key: "actions",
      label: "Actions",
      render: (r) =>
        r.status !== "cancelled" ? (
          <Button variant="danger" onClick={() => handleCancel(r.id)}>
            Cancel
          </Button>
        ) : (
          <span className="text-xs text-slate-400">Cancelled</span>
        ),
    },
  ];

  return (
    <div>
      <PageHeader title="Orders" subtitle="Track store & online orders" />
      <DataTable columns={columns} data={orders} />
    </div>
  );
}
