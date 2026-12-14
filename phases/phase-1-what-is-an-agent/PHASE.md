# Phase 1 - Agents, LLMs, messages and tools (Unit 1, first half)

**Goal:** Explain what an agent is, how an LLM predicts tokens, how chat templates and special tokens frame a conversation, and how a tool is described to a model.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction](lessons/01-unit1__introduction.mdx)
- [ ] [What is an Agent?](lessons/02-unit1__what-are-agents.mdx)
- [ ] [Quick Quiz 1](lessons/03-unit1__quiz1.mdx)
- [ ] [What are LLMs?](lessons/04-unit1__what-are-llms.mdx)
- [ ] [Messages and Special Tokens](lessons/05-unit1__messages-and-special-tokens.mdx)
- [ ] [What are Tools?](lessons/06-unit1__tools.mdx)
- [ ] [Quick Quiz 2](lessons/07-unit1__quiz2.mdx)
- [ ] [unit1/README](lessons/08-unit1__README.md)

## Using your model in this phase
- No model needed for reading. The `what-are-llms` lesson mentions requesting Llama access on the Hub: **skip it**; your chosen provider replaces it.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Define 'agent' in one sentence (Alfred example).
2. Why do special tokens and chat templates exist?
3. How is a tool described so an LLM can choose it?
4. Actions vs tools: what is the difference?

## Lab
Use `tutor.py` and run `/quiz` after each lesson; the course's own quizzes are inside quiz1/quiz2 files.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
