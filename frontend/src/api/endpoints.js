import { apiRequest } from "./client";

export const api = {
  // Dashboard
  getDashboardSummary: () => apiRequest("/dashboard/summary"),

  // Products & Stock
  getProducts: () => apiRequest("/products"),
  createProduct: (data) => apiRequest("/products", { method: "POST", body: JSON.stringify(data) }),
  addVariant: (productId, data) =>
    apiRequest(`/products/${productId}/variants`, { method: "POST", body: JSON.stringify(data) }),
  getLowStock: () => apiRequest("/products/low-stock"),

  // Orders & Customers
  getOrders: () => apiRequest("/orders"),
  createOrder: (data) => apiRequest("/orders", { method: "POST", body: JSON.stringify(data) }),
  cancelOrder: (orderId) => apiRequest(`/orders/${orderId}/cancel`, { method: "POST" }),
  getCustomers: () => apiRequest("/customers"),
  createCustomer: (data) => apiRequest("/customers", { method: "POST", body: JSON.stringify(data) }),

  // Procurement
  getSuppliers: () => apiRequest("/procurement/suppliers"),
  createSupplier: (data) =>
    apiRequest("/procurement/suppliers", { method: "POST", body: JSON.stringify(data) }),
  getPurchaseOrders: () => apiRequest("/procurement/purchase-orders"),
  createPurchaseOrder: (data) =>
    apiRequest("/procurement/purchase-orders", { method: "POST", body: JSON.stringify(data) }),
  getGoodsReceipts: () => apiRequest("/procurement/goods-receipts"),
  createGoodsReceipt: (data) =>
    apiRequest("/procurement/goods-receipts", { method: "POST", body: JSON.stringify(data) }),

  // Returns
  getReturns: () => apiRequest("/returns"),
  createReturn: (data) => apiRequest("/returns", { method: "POST", body: JSON.stringify(data) }),
  approveReturn: (returnId) => apiRequest(`/returns/${returnId}/approve`, { method: "POST" }),

  // Users
  getUsers: () => apiRequest("/users"),
  createUser: (data) => apiRequest("/users", { method: "POST", body: JSON.stringify(data) }),

  // AI Agent
  chatWithAgent: (message, sessionId = "web-session") =>
    apiRequest("/agent/chat", {
      method: "POST",
      body: JSON.stringify({ message, session_id: sessionId }),
    }),
  getAgentLogs: () => apiRequest("/agent/logs"),
  approveAgentLog: (logId) =>
    apiRequest(`/agent/logs/${logId}/approve`, { method: "POST", body: JSON.stringify({}) }),
};
