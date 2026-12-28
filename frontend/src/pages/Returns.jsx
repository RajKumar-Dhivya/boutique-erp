import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  PageHeader,
  StatusBadge,
} from "../components/common/CommonComponents";

export default function Returns() {
  const [returns, setReturns] = useState([]);

  const load = () => api.getReturns().then(setReturns).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleApprove(id) {
    await api.approveReturn(id);
    load();
  }

  const columns = [
    { key: "type", label: "Type" },
    { key: "reason_code", label: "Reason" },
    { key: "qc_result", label: "QC" },
    { key: "status", label: "Status", render: (r) => <StatusBadge status={r.status} /> },
    {
      key: "actions",
      label: "Actions",
      render: (r) =>
        r.status !== "approved" ? (
          <Button onClick={() => handleApprove(r.id)}>Approve</Button>
        ) : (
          <span className="text-xs text-slate-400">Approved</span>
        ),
    },
  ];

  return (
    <div>
      <PageHeader title="Exchanges & Returns" subtitle="Manage QC and return approvals" />
      <DataTable columns={columns} data={returns} />
    </div>
  );
}
