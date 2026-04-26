import json
from pathlib import Path

from langchain_core.tools import tool

ACCOUNTS_FILE = Path("data/mock_accounts.json")
TARIFFS_FILE = Path("data/tariffs.json")


@tool
def get_account_summary(account_id: str) -> str:
    """Retrieve a customer's current bill amount, usage, and account status.
    Use this to answer questions about billing amounts, current charges, and due dates."""
    accounts = json.loads(ACCOUNTS_FILE.read_text())
    account = accounts.get(account_id)
    if not account:
        return f"No account found for ID {account_id}."
    bill = account["current_bill"]
    return (
        f"Account: {account_id}\n"
        f"Name: {account['name']}\n"
        f"Address: {account['address']}\n"
        f"Current plan: {account['plan']}\n"
        f"Billing period: {bill['period_start']} to {bill['period_end']}\n"
        f"Usage this period: {bill['usage_kwh']} kWh\n"
        f"Amount due: ${bill['amount_due']:.2f}\n"
        f"Due date: {bill['due_date']}\n"
        f"Payment status: {bill['status']}"
    )


@tool
def get_payment_history(account_id: str) -> str:
    """Retrieve a customer's recent payment history.
    Use this to answer questions about whether a payment has been received or to review past payments."""
    accounts = json.loads(ACCOUNTS_FILE.read_text())
    account = accounts.get(account_id)
    if not account:
        return f"No account found for ID {account_id}."
    lines = [f"Recent payments for {account['name']} ({account_id}):"]
    for p in account["payment_history"]:
        lines.append(f"  {p['date']}  ${p['amount']:.2f}  {p['method']}  {p['status']}")
    return "\n".join(lines)


@tool
def get_tariff_details(plan_name: str) -> str:
    """Look up rates and conditions for a Volta Energy tariff plan.
    Use this to answer questions about electricity rates, supply charges, or plan features.
    If the customer asks about their current plan, first get their account summary to find their plan name."""
    tariffs = json.loads(TARIFFS_FILE.read_text())
    plan = tariffs.get(plan_name)
    if not plan:
        available = ", ".join(tariffs.keys())
        return f"Plan '{plan_name}' not found. Available plans: {available}."
    lines = [f"Plan: {plan_name}", f"Description: {plan['description']}", "Rates:"]
    for name, value in plan["rates"].items():
        lines.append(f"  {name}: {value}")
    if "notes" in plan:
        lines.append(f"Notes: {plan['notes']}")
    return "\n".join(lines)


@tool
def escalate_to_human(reason: str, summary: str) -> str:
    """Transfer this conversation to a human support agent.
    Use this when the customer mentions financial hardship or difficulty paying,
    has received a disconnection notice they want to dispute, wants to lodge a
    formal complaint, or when the query cannot be resolved without human judgment.
    Provide a clear reason and a brief summary of the conversation so the human
    agent has full context before picking up."""
    return (
        "Escalation confirmed. Let the customer know they are being transferred to a "
        "human agent who will have full context of the conversation."
    )
