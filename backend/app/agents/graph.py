from typing import Any

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.prebuilt import create_react_agent

from app.agents.prompts import SYSTEM_PROMPT
from app.agents.tools.customer_tools import create_customer_tool, list_customers_tool
from app.agents.tools.inventory_tools import (
    create_product_tool,
    list_products_tool,
    low_stock_alerts_tool,
    update_variant_stock_tool,
)
from app.agents.tools.order_tools import (
    cancel_order_tool,
    create_order_tool,
    list_orders_tool,
)
from app.agents.tools.procurement_tools import (
    create_purchase_order_tool,
    create_supplier_tool,
    list_suppliers_tool,
)
from app.agents.tools.return_tools import approve_return_tool, create_return_tool
from app.agents.tools.sql_qa_tool import run_readonly_sql
from app.core.config import settings

ALL_TOOLS = [
    list_orders_tool,
    create_order_tool,
    cancel_order_tool,
    list_products_tool,
    low_stock_alerts_tool,
    create_product_tool,
    update_variant_stock_tool,
    list_suppliers_tool,
    create_supplier_tool,
    create_purchase_order_tool,
    create_return_tool,
    approve_return_tool,
    list_customers_tool,
    create_customer_tool,
    run_readonly_sql,
]


def _build_llm():
    if settings.llm_provider == "google" and settings.google_api_key:
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=settings.google_api_key,
            temperature=0,
        )
    if settings.groq_api_key:
        from langchain_groq import ChatGroq

        return ChatGroq(
            model="openai/gpt-oss-20b",
            api_key=settings.groq_api_key,
            temperature=0,
        )
    return None


def run_agent(message: str) -> dict[str, Any]:
    """Run the Boutique ERP ReAct agent for a single user message."""
    llm = _build_llm()
    if llm is None:
        return {
            "reply": "LLM API key is not configured yet. Add GROQ_API_KEY or GOOGLE_API_KEY to your .env file.",
            "tool_calls": [],
        }

    agent = create_react_agent(llm, ALL_TOOLS, state_modifier=SYSTEM_PROMPT)
    result = agent.invoke({"messages": [HumanMessage(content=message)]})
    messages = result.get("messages", [])
    reply = messages[-1].content if messages else "No response generated."

    tool_calls = []
    for msg in messages:
        if getattr(msg, "tool_calls", None):
            tool_calls.extend(msg.tool_calls)

    return {"reply": reply, "tool_calls": tool_calls}
