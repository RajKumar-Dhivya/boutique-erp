import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  FormInput,
  Modal,
  PageHeader,
} from "../components/common/CommonComponents";

export default function Customers() {
  const [customers, setCustomers] = useState([]);
  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ name: "", phone: "", email: "" });

  const load = () => api.getCustomers().then(setCustomers).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    await api.createCustomer(form);
    setForm({ name: "", phone: "", email: "" });
    setOpen(false);
    load();
  }

  const columns = [
    { key: "name", label: "Name" },
    { key: "phone", label: "Phone" },
    { key: "email", label: "Email" },
    { key: "loyalty_points", label: "Loyalty Points" },
  ];

  return (
    <div>
      <PageHeader
        title="Customers"
        subtitle="Customer directory & loyalty points"
        action={<Button onClick={() => setOpen(true)}>+ Add Customer</Button>}
      />
      <DataTable columns={columns} data={customers} />

      <Modal open={open} title="Add Customer" onClose={() => setOpen(false)}>
        <form onSubmit={handleSubmit}>
          <FormInput
            label="Name"
            required
            value={form.name}
            onChange={(e) => setForm({ ...form, name: e.target.value })}
          />
          <FormInput
            label="Phone"
            value={form.phone}
            onChange={(e) => setForm({ ...form, phone: e.target.value })}
          />
          <FormInput
            label="Email"
            type="email"
            value={form.email}
            onChange={(e) => setForm({ ...form, email: e.target.value })}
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
