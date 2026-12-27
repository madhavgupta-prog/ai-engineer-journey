"""Episode 02 - My first LLM call with the Groq API.

What this script does:
1. Loads secret keys (like GROQ_API_KEY) from a .env file.
2. Sends a system + user message to a Groq-hosted LLM.
3. Prints the model's reply and how many tokens were used.

Run it from the repo root with:  uv run week-01-llm-fundamentals/ep02-first-llm-call/first_call.py
"""

# Load key/value pairs from the .env file into environment variables.
# Always call load_dotenv() BEFORE reading os.environ.
from dotenv import load_dotenv

import os

load_dotenv()

# The Groq client is the official Python SDK for calling Groq's API.
from groq import Groq

# Models on Groq get deprecated/renamed over time, so keep the model name
# in ONE variable at the top. If a call fails, update just this line.
MODEL = "openai/gpt-oss-20b"


def main() -> None:
    # Read the API key we stored in .env (never hardcode keys in code!).
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key or api_key == "your_key_here":
        raise SystemExit(
            "No GROQ_API_KEY found. Copy .env.example to .env and paste your real key."
        )

    # Create the client; it picks up GROQ_API_KEY from the environment.
    client = Groq(api_key=api_key)

    # "messages" is the conversation:
    #  - system: sets the assistant's behaviour/persona.
    #  - user:   what YOU are asking.
    messages = [
        {"role": "system", "content": "You are a friendly teacher for AI engineering beginners."},
        {"role": "user", "content": "In one sentence, what is a Large Language Model?"},
    ]

    # Make the API call (a "chat completion") and get the response.
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )

    # The generated text lives here:
    reply = response.choices[0].message.content
    print("Reply:", reply)

    # Token usage = how much input/output the model processed (costs money!).
    usage = response.usage
    print(f"Usage: prompt={usage.prompt_tokens}, "
          f"completion={usage.completion_tokens}, total={usage.total_tokens}")


if __name__ == "__main__":
    main()
