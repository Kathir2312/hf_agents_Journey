# Phase 3 - Your first agents (Unit 1, hands-on)

**Goal:** Run a hand-rolled agent loop, then build the same idea with smolagents.

## Lessons (original text, unchanged, in course order)
- [ ] [Dummy Agent Library](lessons/01-unit1__dummy-agent-library.mdx)
- [ ] [Let’s Create Our First Agent Using smolagents](lessons/02-unit1__tutorial.mdx)
- [ ] [Unit 1 Final Quiz](lessons/03-unit1__final-quiz.mdx)
- [ ] [Conclusion](lessons/04-unit1__conclusion.mdx)

## Using your model in this phase
- `InferenceClient(...).chat.completions.create(...)` -> `from llm import chat` then `chat(messages, max_tokens=..., stop=[...])` (same `.choices[0].message.content` shape) (dummy agent: **also keep `stop=["Observation:"]`** - that is the point of the lesson).
- `InferenceClientModel(...)` -> `from llm import smol_model` then `model=smol_model()` in the smolagents tutorial.
- If you are not on Colab, ignore the 'Secrets tab' text; `.env` replaces it.
- The lesson's thinking-disabled `extra_body` is specific to Kimi on HF; drop it for other providers.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. What breaks if you do NOT stop generation before 'Observation:'?
2. What does smolagents add on top of your hand-written loop?
3. Which part of the system prompt carries the tool descriptions?

## Lab
Reproduce the dummy agent with `chat()`; hallucinated Observation is the failure the lesson shows. Try a small model and note how it behaves.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
