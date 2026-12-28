import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  FormInput,
  Modal,
  PageHeader,
  StatusBadge,
} from "../components/common/CommonComponents";

export default function Users() {
  const [users, setUsers] = useState([]);
  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ full_name: "", email: "", role: "staff" });

  const load = () => api.getUsers().then(setUsers).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    await api.createUser(form);
    setForm({ full_name: "", email: "", role: "staff" });
    setOpen(false);
    load();
  }

  const columns = [
    { key: "full_name", label: "Name" },
    { key: "email", label: "Email" },
    { key: "role", label: "Role" },
    {
      key: "is_active",
      label: "Status",
      render: (r) => <StatusBadge status={r.is_active ? "confirmed" : "cancelled"} />,
    },
  ];

  return (
    <div>
      <PageHeader
        title="Users & Roles"
        subtitle="Staff, managers, and developers"
        action={<Button onClick={() => setOpen(true)}>+ Add User</Button>}
      />
      <DataTable columns={columns} data={users} />

      <Modal open={open} title="Add User" onClose={() => setOpen(false)}>
        <form onSubmit={handleSubmit}>
          <FormInput
            label="Full Name"
            required
            value={form.full_name}
            onChange={(e) => setForm({ ...form, full_name: e.target.value })}
          />
          <FormInput
            label="Email"
            type="email"
            required
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
          />
          <FormInput
            label="Role (admin / manager / staff / developer)"
            required
            value={form.role}
            onChange={(e) => setForm({ ...form, role: e.target.value })}
          />
          <div className="flex justify-end gap-2 mt-4">
            <Button type="button" variant="secondary" onClick={() => setOpen(false)}>
              Cancel
            </Button>
            <Button type="submit">Save</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
