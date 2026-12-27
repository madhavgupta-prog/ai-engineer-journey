# AI Engineer Learning Journey

My notes and code as I follow the **"AI Engineer in 10 Weeks"** YouTube playlist by *Padho with Pratyush*.

**Week 1 — LLM Fundamentals: in progress** 🚧

## Setup

```powershell
# 1. Install all dependencies (creates/uses .venv at the repo root)
uv sync

# 2. Create your local secrets file (git ignores it)
copy .env.example .env

# 3. Open .env and paste your real Groq API key (get one at console.groq.com)

# 4. Run the first LLM call
uv run week-01-llm-fundamentals/ep02-first-llm-call/first_call.py
```
