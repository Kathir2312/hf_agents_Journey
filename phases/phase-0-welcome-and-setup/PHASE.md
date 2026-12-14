# Phase 0 - Welcome, onboarding and setup

**Goal:** Know how the course works, finish onboarding, and get one model answering from your own machine.

## Lessons (original text, unchanged, in course order)
- [ ] [Welcome to the course 🤗](lessons/01-unit0__introduction.mdx)
- [ ] [Onboarding](lessons/02-unit0__onboarding.mdx)
- [ ] [(Optional) Discord 101](lessons/03-unit0__discord101.mdx)
- [ ] [Live 1. How the course works and Q&A](lessons/04-communication__live1.mdx)

## Using your model in this phase
- Course Step 5 already offers Ollama as the credit-limit fallback. `00-model-connection/` generalises that to four providers; do the smoke test before anything else.

Config lives in `../../00-model-connection/llm.py`; add `sys.path.insert(0, "../../00-model-connection")` or copy `llm.py` next to your notebook.

## Checkpoint questions (answer aloud or to the tutor before moving on)
1. Which provider did you choose and why?
2. Does `python smoke_test.py --agent` print OK?
3. What are the course's four units plus bonuses (syllabus in the intro)?
4. What does the certification process require?

## Lab
Run `00-model-connection/smoke_test.py`. Then run `tutor.py` on the Welcome lesson and ask it to explain the syllabus back to you.

## Tutor
`python ../../tutor.py lessons/<file>` loads that lesson into your model and lets you ask questions, `/quiz`, or `/explain`.
