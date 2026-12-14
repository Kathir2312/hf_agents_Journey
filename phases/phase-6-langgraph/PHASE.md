# Phase 6 - LangGraph framework (Unit 2.3)

**Goal:** State, nodes, edges, conditional edges, StateGraph; build the mail-sorting and document-analysis graphs.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction to LangGraph](lessons/01-unit2__langgraph__introduction.mdx)
- [ ] [What is LangGraph?](lessons/02-unit2__langgraph__when_to_use_langgraph.mdx)
- [ ] [Building Blocks of LangGraph](lessons/03-unit2__langgraph__building_blocks.mdx)
- [ ] [Building Your First LangGraph](lessons/04-unit2__langgraph__first_graph.mdx)
- [ ] [Document Analysis Graph](lessons/05-unit2__langgraph__document_analysis_agent.mdx)
- [ ] [Quick Quiz 1](lessons/06-unit2__langgraph__quiz1.mdx)
- [ ] [Conclusion](lessons/07-unit2__langgraph__conclusion.mdx)

## Using your model in this phase
- `ChatOpenAI(...)` / `ChatHuggingFace(llm=HuggingFaceEndpoint(...))` -> `from llm import langchain_chat` then `chat = langchain_chat()`.
- The lessons use `ChatOpenAI(model="gpt-4o")`; that is just the model slot.
- The document lesson uses a *vision* LLM for images: Haiku works, small local text models will not.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. State / Node / Edge / StateGraph in your own words.
2. Control vs freedom: where does LangGraph sit?
3. How does a conditional edge route?

## Lab
Draw the mail-sorting graph on paper before running it.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
