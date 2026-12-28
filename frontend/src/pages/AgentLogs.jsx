import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  PageHeader,
  StatusBadge,
} from "../components/common/CommonComponents";

export default function AgentLogs() {
  const [logs, setLogs] = useState([]);

  const load = () => api.getAgentLogs().then(setLogs).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleApprove(id) {
    await api.approveAgentLog(id);
    load();
  }

  const columns = [
    { key: "tool_name", label: "Tool" },
    { key: "session_id", label: "Session" },
    {
      key: "draft_payload",
      label: "Payload",
      render: (r) => <code className="text-xs">{JSON.stringify(r.draft_payload)}</code>,
    },
    { key: "status", label: "Status", render: (r) => <StatusBadge status={r.status} /> },
    {
      key: "actions",
      label: "Actions",
      render: (r) =>
        r.status === "queued" ? (
          <Button onClick={() => handleApprove(r.id)}>Approve</Button>
        ) : (
          <span className="text-xs text-slate-400">{r.status}</span>
        ),
    },
  ];

  return (
    <div>
      <PageHeader title="AI Agent Action Logs" subtitle="Audit trail & approvals for AI actions" />
      <DataTable columns={columns} data={logs} />
    </div>
  );
}
