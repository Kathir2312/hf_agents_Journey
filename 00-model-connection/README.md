# Phase 0 pre-step: get ONE model answering (fixes the account/setup block)

You do **not** need both Hugging Face and OpenRouter. Pick the first row that works for you.

| Option | Account needed | Cost | Best when |
|---|---|---|---|
| **A. Claude Haiku** (recommended) | Anthropic API console key | pay per use, small | you want the smallest Claude, reliable tool use, images work |
| **B. OpenRouter free model** | OpenRouter key | free models end in `:free` (rate-limited) | you want no spend |
| **C. Hugging Face token** | free HF account + token | free monthly credits run out (course warns of this) | you want the course exactly as written |
| **D. Ollama (local)** | none | free, uses your RAM/CPU | no accounts at all, offline |

> A claude.ai chat subscription is **not** an API key. For option A, create a key at the Anthropic Console (separate billing).

## Steps (any option)
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env`, set `LLM_PROVIDER` and the matching variables only.
4. `python smoke_test.py --agent`. Seeing `OK` means you are unblocked.

### A. Claude Haiku
`ANTHROPIC_API_KEY=...`, leave `ANTHROPIC_MODEL=claude-haiku-5-5`.

### B. OpenRouter
Create a key, open openrouter.ai/models, filter Free, copy the exact id into `OPENROUTER_MODEL`. Small free models sometimes fail at tool-calling or at writing clean code; if a lesson misbehaves, try another free model before assuming you made a mistake.

### C. Hugging Face
Create a token at huggingface.co/settings/tokens. Use a fine-grained token that allows calling Inference Providers (the lesson says 'read'; if you get a 403 or "credit" error, the token permissions or free credits are the cause). Put it in `HF_TOKEN`.

### D. Ollama
Install from ollama.com, `ollama pull qwen2.5:7b` (the course uses `qwen2:7b`; either works), keep `ollama serve` running. No key needed.

## How the course code maps
| Course line | Replace with |
|---|---|
| `InferenceClientModel(...)` (smolagents) | `smol_model()` |
| `HuggingFaceInferenceAPI(model_name=...)` (LlamaIndex) | `llama_llm()` |
| `ChatOpenAI(...)`, `ChatHuggingFace(...)` (LangGraph/LangChain) | `langchain_chat()` |
| `InferenceClient(...).chat.completions.create` (Unit 1 dummy agent) | `chat(messages, ...)` |

All four are in `llm.py`. Verified here with a mocked model call for all four providers and the smolagents constructors; I could not make real model calls from this sandbox, so `smoke_test.py` is your first real test.

## If `smoke_test.py` fails
- `Missing X` -> that variable isn't in `.env`.
- 401/403 -> wrong or wrongly-scoped key.
- 429 -> rate/credit limit; switch provider by changing one line.
- Ollama connection refused -> `ollama serve` isn't running.
