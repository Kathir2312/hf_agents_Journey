# Phase 8 - Final project (Unit 4)

**Goal:** Understand GAIA, build and submit an agent to the course leaderboard, then plan what to learn next (MCP, A2A).

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction to the Final Unit](lessons/01-unit4__introduction.mdx)
- [ ] [What is GAIA?](lessons/02-unit4__what-is-gaia.mdx)
- [ ] [The Final Hands-On](lessons/03-unit4__hands-on.mdx)
- [ ] [Get Your Certificate Of Excellence](lessons/04-unit4__get-your-certificate.mdx)
- [ ] [Conclusion of the Course](lessons/05-unit4__conclusion.mdx)
- [ ] [What Should You Learn Now?](lessons/06-unit4__additional-readings.mdx)

## Using your model in this phase
- Final project is built on Hugging Face Spaces and needs a free HF account and token even if you develop with another provider. Use `smol_model()`/`llama_llm()` inside your Space code only if you add your key as a Space secret.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. What makes GAIA hard for agents?
2. What is the submission process?

## Lab
Run your agent locally on the sample GAIA questions first.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
