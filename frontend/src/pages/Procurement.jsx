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

export default function Procurement() {
  const [suppliers, setSuppliers] = useState([]);
  const [pos, setPos] = useState([]);
  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ name: "", city: "", phone: "" });

  const load = () => {
    api.getSuppliers().then(setSuppliers).catch(console.error);
    api.getPurchaseOrders().then(setPos).catch(console.error);
  };
  useEffect(() => {
    load();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    await api.createSupplier(form);
    setForm({ name: "", city: "", phone: "" });
    setOpen(false);
    load();
  }

  return (
    <div className="space-y-8">
      <div>
        <PageHeader
          title="Procurement"
          subtitle="Suppliers & Purchase Orders"
          action={<Button onClick={() => setOpen(true)}>+ Add Supplier</Button>}
        />
        <DataTable
          columns={[
            { key: "name", label: "Supplier" },
            { key: "city", label: "City" },
            { key: "phone", label: "Phone" },
            { key: "gstin", label: "GSTIN" },
          ]}
          data={suppliers}
        />
      </div>

      <div>
        <h2 className="text-lg font-semibold text-slate-900 mb-3">Purchase Orders</h2>
        <DataTable
          columns={[
            { key: "po_number", label: "PO Number" },
            { key: "status", label: "Status", render: (r) => <StatusBadge status={r.status} /> },
            { key: "total_amount", label: "Amount", render: (r) => `₹${r.total_amount}` },
            { key: "expected_date", label: "Expected Date" },
          ]}
          data={pos}
        />
      </div>

      <Modal open={open} title="Add Supplier" onClose={() => setOpen(false)}>
        <form onSubmit={handleSubmit}>
          <FormInput
            label="Supplier Name"
            required
            value={form.name}
            onChange={(e) => setForm({ ...form, name: e.target.value })}
          />
          <FormInput
            label="City"
            value={form.city}
            onChange={(e) => setForm({ ...form, city: e.target.value })}
          />
          <FormInput
            label="Phone"
            value={form.phone}
            onChange={(e) => setForm({ ...form, phone: e.target.value })}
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
