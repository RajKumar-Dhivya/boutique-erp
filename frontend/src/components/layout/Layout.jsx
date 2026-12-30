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
    <div className="min-h-screen flex flex-col md:flex-row bg-slate-50">
      {/* Desktop Sidebar */}
      <aside className="hidden md:flex w-60 bg-slate-900 text-slate-100 flex-col shrink-0">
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

      {/* Main Content */}
      <main className="flex-1 p-4 pb-24 md:p-8 overflow-y-auto">{children}</main>

      {/* Mobile Bottom Navigation */}
      <nav className="md:hidden fixed bottom-0 inset-x-0 z-30 bg-slate-900 text-slate-300 border-t border-slate-800 flex items-center justify-around px-1 py-1.5 overflow-x-auto">
        {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            end={to === "/"}
            className={({ isActive }) =>
              `flex flex-col items-center justify-center px-2 py-1 rounded-lg text-[10px] font-medium min-w-[44px] ${
                isActive ? "text-indigo-400" : "text-slate-400 hover:text-white"
              }`
            }
          >
            <Icon className="w-5 h-5 mb-0.5" />
            <span className="truncate max-w-[52px]">{label.split(" ")[0]}</span>
          </NavLink>
        ))}
      </nav>

      <ChatWidget />
    </div>
  );
}
