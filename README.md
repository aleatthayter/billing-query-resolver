# Billing Query Resolver

A customer-facing AI support agent for an energy retailer, handling billing enquiries, tariff questions, and account queries over a multi-turn conversation. Demonstrates tool use, context retention across turns, and rules-based escalation to a human agent.

Built with Python, LangChain, and Claude (Anthropic).

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set environment variables:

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

You are playing the role of the customer (account ACC-10042, Sarah Chen). The agent has access to her account, billing, and tariff data. Try:

- "Why is my bill so high this month?"
- "What rate am I on?"
- "Has my last payment gone through?"
- "I can't afford to pay this bill" — triggers escalation to a human agent

## Project structure

```
main.py              # entry point
agent/
  agent.py           # conversation loop, LLM setup, tool execution
  tools.py           # tool definitions (account summary, payments, tariff, escalation)
data/
  mock_accounts.json # mock customer account data
  tariffs.json       # mock tariff plan data
```
