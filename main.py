from datetime import datetime
from models import ChatMessage, ChatTranscript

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

total_input_tokens = 0
total_output_tokens = 0


print("PE Investment Analyst CLI")
print("Commands: /tokens | /save | exit | quit\n")


while True:
    user_input = input("You: ").strip()

    # Exit command
    if user_input.lower() in {"exit", "quit"}:
        print("Goodbye.")
        break

    # Token usage command
    if user_input.lower() == "/tokens":
        input_cost = (total_input_tokens / 1_000_000) * 3
        output_cost = (total_output_tokens / 1_000_000) * 15
        estimated_cost = input_cost + output_cost

        print("\nSession Token Usage")
        print("-------------------")
        print(f"Input tokens:  {total_input_tokens}")
        print(f"Output tokens: {total_output_tokens}")
        print(f"Total tokens:  {total_input_tokens + total_output_tokens}")
        print(f"Estimated cost: ${estimated_cost:.6f}\n")

        continue

    # Save conversation command
    if user_input.lower() == "/save":
        transcript = ChatTranscript(
            created_at=datetime.now(),
            messages=[
                ChatMessage(
                    role=message["role"],
                    content=message["content"],
                )
                for message in history
            ],
            total_input_tokens=total_input_tokens,
            total_output_tokens=total_output_tokens,
        )

        filename = "conversation.json"

        with open(filename, "w", encoding="utf-8") as file:
            file.write(transcript.model_dump_json(indent=2))

        print(f"\nConversation saved to {filename}\n")
        continue

    # Add user's message to conversation history
    history.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    print("\nInvestment Analyst:\n")

    # Send conversation to Claude with streaming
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

    # Add Claude's response to conversation history
    history.append(
        {
            "role": "assistant",
            "content": assistant_reply,
        }
    )

    # Track token usage
    total_input_tokens += final_message.usage.input_tokens
    total_output_tokens += final_message.usage.output_tokens

    print("\n")