# Phase 4 - smolagents framework (Unit 2.1)

**Goal:** Choose between CodeAgent and ToolCallingAgent, write tools (`@tool`, `Tool` class, Hub, Spaces, LangChain, MCP), build retrieval, multi-agent and vision/browser agents.

## Lessons (original text, unchanged, in course order)
- [ ] [Frameworks for AI Agents](lessons/01-unit2__introduction.mdx)
- [ ] [Introduction to smolagents](lessons/02-unit2__smolagents__introduction.mdx)
- [ ] [Why use smolagents?](lessons/03-unit2__smolagents__why_use_smolagents.mdx)
- [ ] [Quick Quiz 1](lessons/04-unit2__smolagents__quiz1.mdx)
- [ ] [Building Agents That Use Code](lessons/05-unit2__smolagents__code_agents.mdx)
- [ ] [Writing actions as code snippets or JSON blobs](lessons/06-unit2__smolagents__tool_calling_agents.mdx)
- [ ] [Tools](lessons/07-unit2__smolagents__tools.mdx)
- [ ] [Retrieval Agents](lessons/08-unit2__smolagents__retrieval_agents.mdx)
- [ ] [Quick Quiz 2](lessons/09-unit2__smolagents__quiz2.mdx)
- [ ] [Multi-Agent Systems](lessons/10-unit2__smolagents__multi_agent_systems.mdx)
- [ ] [Vision and Browser agents](lessons/11-unit2__smolagents__vision_agents.mdx)
- [ ] [Final Quiz](lessons/12-unit2__smolagents__final_quiz.mdx)
- [ ] [Conclusion](lessons/13-unit2__smolagents__conclusion.mdx)

## Using your model in this phase
- `InferenceClientModel(...)` -> `from llm import smol_model` then `model=smol_model()` everywhere (it is the default arg in nearly every snippet).
- Where a snippet passes `InferenceClientModel("Qwen/...")`, just use `smol_model()`.
- Vision lesson: needs a **vision-capable** model. Claude Haiku accepts images; for others choose a vision model in `.env`.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Code vs JSON actions: trade-offs?
2. `@tool` vs `Tool` subclass?
3. How does a manager agent delegate to a managed agent?
4. What makes a vision/browser agent different?

## Lab
Rebuild Alfred's party-planning agent with your own tool.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
