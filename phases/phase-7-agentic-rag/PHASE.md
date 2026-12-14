# Phase 7 - Agentic RAG use case: the gala (Unit 3)

**Goal:** Combine retrieval, web search, weather and Hub-stats tools into Alfred, the gala agent, in smolagents, LlamaIndex and LangGraph.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction to Use Case for Agentic RAG](lessons/01-unit3__agentic-rag__introduction.mdx)
- [ ] [Agentic Retrieval Augmented Generation (RAG)](lessons/02-unit3__agentic-rag__agentic-rag.mdx)
- [ ] [Creating a RAG Tool for Guest Stories](lessons/03-unit3__agentic-rag__invitees.mdx)
- [ ] [Building and Integrating Tools for Your Agent](lessons/04-unit3__agentic-rag__tools.mdx)
- [ ] [Creating Your Gala Agent](lessons/05-unit3__agentic-rag__agent.mdx)
- [ ] [Conclusion](lessons/06-unit3__agentic-rag__conclusion.mdx)
- [ ] [unit3/README](lessons/07-unit3__README.md)

## Using your model in this phase
- `InferenceClientModel(...)` -> `from llm import smol_model` then `model=smol_model()`; `HuggingFaceInferenceAPI(model_name=...)` -> `from llm import llama_llm` then `llm = llama_llm()`; `ChatOpenAI(...)` / `ChatHuggingFace(llm=HuggingFaceEndpoint(...))` -> `from llm import langchain_chat` then `chat = langchain_chat()` (pick one framework tab and stay on it).

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Why agentic RAG rather than plain RAG?
2. How does the guest-story retriever work?
3. Which tools did Alfred get and why?

## Lab
Add one tool of your own to Alfred.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
