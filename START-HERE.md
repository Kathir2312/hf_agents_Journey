# Hugging Face Agents Course: your phased journey

**What's here**
- `00-model-connection/`: one `llm.py` that swaps any provider (Claude Haiku, OpenRouter, Hugging Face, Ollama) into the course's code. Start with its README.
- `phases/`: 12 phases. Each has `PHASE.md` (goal, ordered checklist, model swaps, checkpoint questions, lab) and `lessons/` containing the **original English lesson files, byte-for-byte**.
- `tutor.py`: loads a lesson into your model so you can ask questions, `/quiz`, `/explain`.
- `JOURNEY.md`: tick-box progress.

**Nothing was dropped.** All 77 English lesson files are copied unmodified (checked by SHA-256 against the source). The course's images and some notebooks live on huggingface.co and are linked from the lessons, not copied.

**Order:** setup -> Phase 0 -> 1 -> 2 -> 3 -> 4 -> (5 and/or 6) -> 7 -> 8 -> bonuses. Phases 5 and 6 are alternatives to Phase 4's framework; do at least one more besides smolagents before Phase 7.

Source: github.com/huggingface/agents-course (licence in repo root).
