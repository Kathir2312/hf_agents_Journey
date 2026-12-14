# Bonus 1 - Fine-tuning for function-calling

**Goal:** How a model learns to emit tool calls, and LoRA fine-tuning for it.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction](lessons/01-bonus-unit1__introduction.mdx)
- [ ] [What is Function Calling?](lessons/02-bonus-unit1__what-is-function-calling.mdx)
- [ ] [Let's Fine-Tune your model for Function-calling](lessons/03-bonus-unit1__fine-tuning.mdx)
- [ ] [Conclusion](lessons/04-bonus-unit1__conclusion.mdx)

## Using your model in this phase
- Fine-tuning needs a GPU (Colab). Optional; reading works without one.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. What is a function call at token level?
2. What does LoRA change?

## Lab
Read-only is fine.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
