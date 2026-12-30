import React, { useEffect, useState } from "react";
import { api } from "../api/endpoints";
import {
  Button,
  DataTable,
  FormInput,
  Modal,
  PageHeader,
} from "../components/common/CommonComponents";

export default function Products() {
  const [products, setProducts] = useState([]);
  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ sku_code: "", title: "", category: "", base_price: "" });

  const load = () => api.getProducts().then(setProducts).catch(console.error);
  useEffect(() => {
    load();
  }, []);

  async function handleSubmit(e) {
    e.preventDefault();
    await api.createProduct({ ...form, base_price: Number(form.base_price) });
    setForm({ sku_code: "", title: "", category: "", base_price: "" });
    setOpen(false);
    load();
  }

  const columns = [
    { key: "sku_code", label: "SKU" },
    { key: "title", label: "Title" },
    { key: "category", label: "Category" },
    { key: "base_price", label: "Base Price", render: (r) => `₹${r.base_price}` },
    { key: "gst_rate", label: "GST %", render: (r) => `${r.gst_rate}%` },
    { key: "variants", label: "Variants", render: (r) => r.variants?.length || 0 },
    {
      key: "stock_qty",
      label: "Total Stock Qty",
      render: (r) => (r.variants || []).reduce((sum, v) => sum + (v.stock_qty || 0), 0),
    },
  ];

  return (
    <div>
      <PageHeader
        title="Products & Inventory"
        subtitle="Manage catalog SKUs, variants, and stock"
        action={<Button onClick={() => setOpen(true)}>+ Add Product</Button>}
      />
      <DataTable columns={columns} data={products} />

      <Modal open={open} title="Add Product" onClose={() => setOpen(false)}>
        <form onSubmit={handleSubmit}>
          <FormInput
            label="SKU Code"
            required
            value={form.sku_code}
            onChange={(e) => setForm({ ...form, sku_code: e.target.value })}
          />
          <FormInput
            label="Title"
            required
            value={form.title}
            onChange={(e) => setForm({ ...form, title: e.target.value })}
          />
          <FormInput
            label="Category"
            required
            value={form.category}
            onChange={(e) => setForm({ ...form, category: e.target.value })}
          />
          <FormInput
            label="Base Price (₹)"
            type="number"
            required
            value={form.base_price}
            onChange={(e) => setForm({ ...form, base_price: e.target.value })}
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
