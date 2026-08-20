# Week 2 CLI Chatbot

This repository contains my Week 2 homework for the AI Engineer Career Pivot Program.

The project is a streaming command-line chatbot powered by the Anthropic Claude API. The chatbot is designed as a private equity investment analyst focused on Southeast Asia.

## Features

* Streaming Claude responses
* Custom private equity investment analyst system prompt
* Multi-turn conversation history
* `/tokens` command for token usage and estimated API cost
* `/save` command to save the conversation as JSON
* Pydantic model for transcript validation
* API key loaded securely from `.env`

## Project Structure

```text
week2-cli-chatbot/
├── main.py
├── config.py
├── models.py
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the repository

```powershell
git clone <repository-url>
cd week2-cli-chatbot
```

### 2. Create a virtual environment

```powershell
uv venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```powershell
uv pip install anthropic pydantic python-dotenv
```

### 4. Create a `.env` file

Create a file named `.env` in the project root:

```text
ANTHROPIC_API_KEY=your_api_key_here
```

The `.env` file is ignored by Git and should never be committed.

## Running the Chatbot

Run:

```powershell
python main.py
```

You should see:

```text
PE Investment Analyst CLI
Commands: /tokens | /save | exit | quit
```

You can then ask investment-related questions directly in the terminal.

Example:

```text
You: What are the key risks when investing in a restaurant chain?
```

## Commands

### `/tokens`

Displays cumulative token usage and estimated API cost for the current session.

Example:

```text
Session Token Usage
-------------------
Input tokens:  771
Output tokens: 467
Total tokens:  1238
Estimated cost: $0.009318
```

### `/save`

Saves the current conversation to:

```text
conversation.json
```

The transcript is validated using Pydantic and includes:

* Creation timestamp
* Conversation messages
* Total input tokens
* Total output tokens

### `exit` or `quit`

Ends the chatbot session.

## Conversation History

The Claude API is stateless, so the application maintains conversation history locally and sends the full history with each new request.

This allows the chatbot to remember previous messages during the current session.

For example:

```text
You: My first company is Nusantara Foods.

You: What should I diligence first?

You: What company did I mention first?
```

The chatbot should correctly answer:

```text
Nusantara Foods
```

## Token Cost Calculation

This project estimates usage cost using the following assumed Claude Sonnet pricing:

```text
Input:  $3 per 1,000,000 tokens
Output: $15 per 1,000,000 tokens
```

The estimated cost is calculated as:

```text
Input Cost
= Input Tokens / 1,000,000 × $3

Output Cost
= Output Tokens / 1,000,000 × $15

Total Cost
= Input Cost + Output Cost
```

Example using:

```text
771 input tokens
467 output tokens
```

Input cost:

```text
771 / 1,000,000 × $3
= $0.002313
```

Output cost:

```text
467 / 1,000,000 × $15
= $0.007005
```

Estimated total:

```text
$0.002313 + $0.007005
= $0.009318
```

An important observation is that input cost generally increases as the conversation becomes longer because the full conversation history is sent again with every API request.

## What I Learned

This exercise helped me understand how an LLM API differs from a normal chatbot interface. The API itself does not retain conversation history, so memory needs to be managed by the application.

I also learned how streaming improves the user experience, how token usage translates into API cost, and how Pydantic can be reused to validate structured application data such as saved conversation transcripts.
