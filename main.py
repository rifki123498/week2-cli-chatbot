import anthropic

from config import API_KEY


client = anthropic.Anthropic(api_key=API_KEY)

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=300,
    messages=[
        {
            "role": "user",
            "content": "Explain private equity due diligence in 3 concise bullets.",
        }
    ],
)

print(response.content[0].text)

print("\nToken usage:")
print(response.usage)