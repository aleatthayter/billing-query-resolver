# Billing Query Resolver

A customer support AI agent for an energy retailer that handles billing enquiries, account queries, and tariff questions across a multi-turn conversation — with tool use, context retention, and rules-based escalation to a human agent.

## The Problem

Billing queries at an energy retailer are high-volume and repetitive — account balances, payment status, rate explanations. They are also the first touchpoint for customers in financial hardship, where a missed escalation has real consequences. This agent handles the routine tier, grounds every answer in live account data, and escalates consistently when it should.

## How It Works

The agent decides which tool to call based on the customer's question, retrieves the relevant data, and responds. Context is retained across turns so the customer does not need to repeat themselves.

**Tools available:**
- `get_account_summary` — balance, plan, billing period
- `get_payment_history` — recent transactions and overdue status
- `get_tariff_details` — rate, usage charges, supply charge
- `escalate_to_human` — triggered for hardship, disconnection disputes, and complaints

Escalation to a human agent passes a full conversation summary so the handover is seamless. The agent escalates on every mention of hardship — no discretion, no misses.

## Tech Stack

Python · Claude (Anthropic) · LangChain

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
export ANTHROPIC_API_KEY=your-key

# Optional: LangSmith tracing
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY=your-langsmith-key
export LANGCHAIN_PROJECT=billing-query-resolver
```

## Usage

```bash
python main.py
```

You are playing the role of the customer (account ACC-10042, Sarah Chen). Try:

- `"Why is my bill so high this month?"`
- `"What rate am I on?"`
- `"Has my last payment gone through?"`
- `"I can't afford to pay this"` — triggers escalation to a human agent

## Project Structure

```
main.py              # entry point
agent/
  agent.py           # conversation loop, LLM setup, tool execution
  tools.py           # tool definitions
data/
  mock_accounts.json # mock customer account data
  tariffs.json       # mock tariff plan data
```
