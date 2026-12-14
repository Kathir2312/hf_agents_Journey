# Bonus 3 - Agents in games (Pokemon)

**Goal:** Agents in games, and building a battle agent with poke-env.

## Lessons (original text, unchanged, in course order)
- [ ] [Introduction](lessons/01-bonus-unit3__introduction.mdx)
- [ ] [The State of the Art in Using LLMs in Games](lessons/02-bonus-unit3__state-of-art.mdx)
- [ ] [From LLMs to AI Agents](lessons/03-bonus-unit3__from-llm-to-agents.mdx)
- [ ] [Build Your Own Pokémon Battle Agent](lessons/04-bonus-unit3__building_your_pokemon_agent.mdx)
- [ ] [Launching Your Pokémon Battle Agent](lessons/05-bonus-unit3__launching_agent_battle.mdx)
- [ ] [Conclusion](lessons/06-bonus-unit3__conclusion.mdx)

## Using your model in this phase
- Agents here call the LLM once per turn; latency matters, so prefer a fast model like Haiku.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Why are agents slow in games?
2. What does LLMAgentBase do?

## Lab
Optional.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
