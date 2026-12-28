import React from "react";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import Layout from "./components/layout/Layout";
import AgentLogs from "./pages/AgentLogs";
import Customers from "./pages/Customers";
import Dashboard from "./pages/Dashboard";
import Orders from "./pages/Orders";
import Procurement from "./pages/Procurement";
import Products from "./pages/Products";
import Returns from "./pages/Returns";
import Users from "./pages/Users";

export default function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/products" element={<Products />} />
          <Route path="/orders" element={<Orders />} />
          <Route path="/customers" element={<Customers />} />
          <Route path="/procurement" element={<Procurement />} />
          <Route path="/returns" element={<Returns />} />
          <Route path="/users" element={<Users />} />
          <Route path="/agent-logs" element={<AgentLogs />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}
