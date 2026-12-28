import json
import re

from langchain_core.tools import tool
from sqlalchemy import text

from app.core.database import SessionLocal

FORBIDDEN_SQL = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|GRANT|REVOKE)\b",
    re.IGNORECASE,
)


@tool
def run_readonly_sql(query: str) -> str:
    """Execute a read-only SELECT query against the PostgreSQL database to answer user questions.
    Available tables: users_roles, products, product_variants, stock_ledger, suppliers,
    purchase_orders, goods_receipts, customers, orders, order_items, exchanges_returns, agent_action_logs.
    """
    cleaned = query.strip().rstrip(";")
    if not cleaned.lower().startswith("select") or FORBIDDEN_SQL.search(cleaned):
        return json.dumps({"error": "Only read-only SELECT queries are allowed."})

    with SessionLocal() as db:
        result = db.execute(text(cleaned))
        rows = [dict(row._mapping) for row in result.fetchmany(50)]
        return json.dumps(rows, default=str)
