# Phase 2 - The Thought-Action-Observation cycle (Unit 1, middle)

**Goal:** Trace an agent loop by hand: Thought, Action (JSON / code / function-calling, stop-and-parse), Observation appended to context, repeat.

## Lessons (original text, unchanged, in course order)
- [ ] [Understanding AI Agents through the Thought-Action-Observation Cycle](lessons/01-unit1__agent-steps-and-structure.mdx)
- [ ] [Thought, Internal Reasoning and the Re-Act Approach](lessons/02-unit1__thoughts.mdx)
- [ ] [Actions, Enabling the Agent to Engage with Its Environment](lessons/03-unit1__actions.mdx)
- [ ] [Observe, Integrating Feedback to Reflect and Adapt](lessons/04-unit1__observations.mdx)

## Using your model in this phase
- Conceptual only. Next phase runs it.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Walk the weather agent through one full cycle.
2. CoT vs ReAct: difference?
3. What is 'stop and parse' and why stop generation?
4. How are observations appended?

## Lab
Ask the tutor to role-play a tool-less agent and make *you* act as the tool, returning Observations.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
