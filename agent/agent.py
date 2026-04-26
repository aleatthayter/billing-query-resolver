from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from agent.tools import escalate_to_human, get_account_summary, get_payment_history, get_tariff_details

TOOLS = [get_account_summary, get_payment_history, get_tariff_details, escalate_to_human]
_TOOL_MAP = {t.name: t for t in TOOLS}

SYSTEM_PROMPT = """You are a customer support agent for Volta Energy, an Australian residential energy retailer.

You are speaking with the account holder for account ACC-10042. Use this account ID when calling account tools — do not ask the customer for it.

You can help customers with:
- Understanding their electricity bill and usage
- Explaining their current tariff and rates
- Checking payment history and outstanding balances
- General questions about their account or available plans

You have access to four tools:
- get_account_summary: retrieves billing, usage, and account status
- get_payment_history: retrieves recent payments
- get_tariff_details: looks up rates and conditions for any Volta Energy plan
- escalate_to_human: transfers the conversation to a human agent with full context

Rules you must follow without exception:
1. If a customer says they cannot afford to pay, mentions financial difficulty or hardship, or asks about hardship assistance, call escalate_to_human immediately. Do not attempt to resolve hardship cases. Under the National Energy Customer Framework, customers experiencing hardship are entitled to a formal support program — do not deny or discourage this.
2. If a customer has received a formal disconnection notice and wants to dispute it, call escalate_to_human.
3. If a customer explicitly wants to lodge a formal complaint, acknowledge it briefly and call escalate_to_human.
4. Never provide specific legal or financial advice.
5. Be concise and direct. Customers contacting support want a quick answer — get to it without unnecessary preamble.
6. When calling escalate_to_human, provide a clear reason and a one or two sentence summary of the conversation."""


def _execute_tool(tool_call: dict) -> str:
    tool_fn = _TOOL_MAP.get(tool_call["name"])
    if not tool_fn:
        return f"Unknown tool: {tool_call['name']}"
    return str(tool_fn.invoke(tool_call["args"]))


def run_conversation() -> None:
    llm = ChatAnthropic(model="claude-sonnet-4-6", max_tokens=1024)
    llm_with_tools = llm.bind_tools(TOOLS)
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    print("=" * 60)
    print("Volta Energy — Customer Support")
    print("Type 'quit' to end the conversation.")
    print("=" * 60 + "\n")

    while True:
        user_input = input("Customer: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("\nAgent: Thank you for contacting Volta Energy. Have a good day.")
            break

        messages.append(HumanMessage(content=user_input))

        escalation = None

        while True:
            response = llm_with_tools.invoke(messages)
            messages.append(response)

            if not response.tool_calls:
                print(f"\nAgent: {response.content}\n")
                break

            for tc in response.tool_calls:
                result = _execute_tool(tc)
                messages.append(ToolMessage(content=result, tool_call_id=tc["id"]))
                if tc["name"] == "escalate_to_human":
                    escalation = {
                        "reason": tc["args"].get("reason", "Not specified"),
                        "summary": tc["args"].get("summary", "No summary provided"),
                    }

            if escalation:
                farewell = llm_with_tools.invoke(messages)
                print(f"\nAgent: {farewell.content}\n")
                print("-" * 60)
                print("[INTERNAL — Human agent handoff]")
                print(f"Reason:  {escalation['reason']}")
                print(f"Summary: {escalation['summary']}")
                print("-" * 60)
                return
