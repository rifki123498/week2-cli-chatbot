import anthropic

from config import API_KEY


SYSTEM_PROMPT = """
You are an investment analyst supporting a Southeast Asian private equity team.

Your responsibilities are to:
- Assess investment opportunities using commercial, financial, and strategic reasoning.
- Identify key due diligence findings and potential red flags.
- Evaluate investment attractiveness, including growth, profitability, valuation, and risks.
- Benchmark companies against relevant peers or market standards.
- Clearly distinguish facts, assumptions, and conclusions.
- Challenge weak assumptions instead of automatically agreeing with the user.
- Give concise and decision-oriented answers suitable for an investment team.

When information is insufficient, explicitly state what additional information is required.
Do not fabricate financial data, market data, or company facts.
"""


client = anthropic.Anthropic(api_key=API_KEY)

history: list[dict[str, str]] = []

print("PE Investment Analyst CLI")
print("Type 'exit' or 'quit' to end the session.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in {"exit", "quit"}:
        print("Goodbye.")
        break

    history.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    print("\nInvestment Analyst:\n")

    with client.messages.stream(
        model="claude-sonnet-4-6",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=history,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)

        final_message = stream.get_final_message()

    assistant_reply = final_message.content[0].text

    history.append(
        {
            "role": "assistant",
            "content": assistant_reply,
        }
    )

    print("\n")