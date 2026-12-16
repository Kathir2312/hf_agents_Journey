# Course notebooks, runnable with your own model

Downloaded unmodified from huggingface.co/agents-course/notebooks, then each `.ipynb` got **one extra first cell**
(`import llm_shim`) that points the course's Hugging Face / OpenAI model classes at the provider in `00-model-connection/.env`.
Everything else is the original code.

## Run locally
```bash
cd 00-model-connection && cp .env.example .env     # set provider + key, then:
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt jupyterlab ipykernel
python smoke_test.py                                # must print OK
cd .. && jupyter lab notebooks/                     # or open the folder in VS Code
```
Run cell 1 (the shim) first, then top to bottom. Install the framework each notebook needs in its own `pip install` cell (they're already in the notebooks).

## Notebook map
| Notebook | Phase | Notes |
|---|---|---|
| unit1/dummy_agent_library | 3 | keep `stop=["Observation:"]`; shim ignores the HF-only `extra_body` |
| unit2/smolagents/* (6 notebooks + vision_web_browser.py) | 4 | `InferenceClientModel` -> your model. `multiagent_notebook` asks for SERPAPI key; `vision_agents` needs an OpenAI-style key and a vision model; `vision_web_browser.py` needs Selenium/Chrome |
| unit2/llama-index/* (4) | 5 | needs the llama-index integration for your provider (see requirements.txt) |
| unit2/langgraph/* (2) | 6 | `ChatOpenAI(gpt-4o)` -> your model; `agent.ipynb` has an image step that needs a vision model (Haiku ok) |
| bonus-unit1 | Bonus 1 | GPU + HF write token; shim does nothing here |
| bonus-unit2 | Bonus 2 | needs Langfuse keys for traces |

Cells that read Colab secrets (`google.colab.userdata`) fall back harmlessly when run locally; set those keys (SerpAPI, Langfuse) as environment variables instead.

Limits: smolagents `CodeAgent` quality depends on the model. Tiny/free models may write broken code; Haiku-class or larger is fine.
Verified: the shim with mocked model calls only. I haven't executed the notebooks end-to-end against a live model.
