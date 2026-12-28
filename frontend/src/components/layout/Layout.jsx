import React from "react";
import { NavLink } from "react-router-dom";
import {
  Bot,
  LayoutDashboard,
  Package,
  RotateCcw,
  ShoppingBag,
  Truck,
  UserCog,
  Users,
} from "lucide-react";
import ChatWidget from "../chat/ChatWidget";

const NAV_ITEMS = [
  { to: "/", label: "Dashboard", icon: LayoutDashboard },
  { to: "/products", label: "Products", icon: Package },
  { to: "/orders", label: "Orders", icon: ShoppingBag },
  { to: "/customers", label: "Customers", icon: Users },
  { to: "/procurement", label: "Procurement", icon: Truck },
  { to: "/returns", label: "Returns", icon: RotateCcw },
  { to: "/users", label: "Users & Roles", icon: UserCog },
  { to: "/agent-logs", label: "Agent Logs", icon: Bot },
];

export default function Layout({ children }) {
  return (
    <div className="min-h-screen flex bg-slate-50">
      <aside className="w-60 bg-slate-900 text-slate-100 flex flex-col shrink-0">
        <div className="px-5 py-5 border-b border-slate-800">
          <span className="text-lg font-bold tracking-tight text-white">Boutique ERP</span>
          <p className="text-xs text-slate-400 mt-0.5">AI-Powered Store Ops</p>
        </div>
        <nav className="flex-1 p-3 space-y-1">
          {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
            <NavLink
              key={to}
              to={to}
              end={to === "/"}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition ${
                  isActive
                    ? "bg-indigo-600 text-white"
                    : "text-slate-300 hover:bg-slate-800 hover:text-white"
                }`
              }
            >
              <Icon className="w-4 h-4" />
              {label}
            </NavLink>
          ))}
        </nav>
      </aside>

      <main className="flex-1 p-8 overflow-y-auto">{children}</main>
      <ChatWidget />
    </div>
  );
}
