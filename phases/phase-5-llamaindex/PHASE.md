# Phase 5 - LlamaIndex framework (Unit 2.2)

**Goal:** Components (loading, indexing, query engines), tools, agents, and event-driven workflows with state.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction to LLamaIndex](lessons/01-unit2__llama-index__introduction.mdx)
- [ ] [Introduction to LlamaHub](lessons/02-unit2__llama-index__llama-hub.mdx)
- [ ] [What are Components in LlamaIndex?](lessons/03-unit2__llama-index__components.mdx)
- [ ] [Using Tools in LlamaIndex](lessons/04-unit2__llama-index__tools.mdx)
- [ ] [Quick Quiz 1](lessons/05-unit2__llama-index__quiz1.mdx)
- [ ] [Using Agents in LlamaIndex](lessons/06-unit2__llama-index__agents.mdx)
- [ ] [Creating Agentic Workflows in LlamaIndex](lessons/07-unit2__llama-index__workflows.mdx)
- [ ] [Quick Quiz 2](lessons/08-unit2__llama-index__quiz2.mdx)
- [ ] [Conclusion](lessons/09-unit2__llama-index__conclusion.mdx)
- [ ] [unit2/llama-index/README](lessons/10-unit2__llama-index__README.md)

## Using your model in this phase
- `HuggingFaceInferenceAPI(model_name=...)` -> `from llm import llama_llm` then `llm = llama_llm()`.
- Install the matching integration package (see `requirements.txt`).
- Embeddings in the course use a Hugging Face embedding model that downloads locally; no API needed.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. QueryEngine vs FunctionTool?
2. What is a Workflow step/event?
3. How does `Context` keep state?

## Lab
Make a QueryEngineTool over a small text file and ask the agent questions.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
