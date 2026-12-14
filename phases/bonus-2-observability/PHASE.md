# Bonus 2 - Observability and evaluation

**Goal:** Traces, spans, metrics; offline vs online evaluation.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction](lessons/01-bonus-unit2__introduction.mdx)
- [ ] [What is agent observability and evaluation?](lessons/02-bonus-unit2__what-is-agent-observability-and-evaluation.mdx)
- [ ] [Monitoring and evaluating agents](lessons/03-bonus-unit2__monitoring-and-evaluating-agents-notebook.mdx)
- [ ] [Quiz](lessons/04-bonus-unit2__quiz.mdx)

## Using your model in this phase
- `InferenceClientModel(...)` -> `from llm import smol_model` then `model=smol_model()`; the notebook also sets `HF_TOKEN`, ignore it.
- Needs a Langfuse (or similar) account for traces.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Trace vs span?
2. Offline vs online evaluation?

## Lab
Instrument the Phase 3 agent.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
