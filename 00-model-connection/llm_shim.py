"""Import this FIRST in a course notebook (the patcher adds it as cell 1).
It re-points the course's Hugging Face / OpenAI model classes at the provider in .env,
so the notebook cells run unchanged. Original notebooks stay valid on Colab."""
import sys, types
import llm  # noqa: F401  (loads .env, validates provider)


def _install(modname, **attrs):
    try:
        mod = __import__(modname, fromlist=["_"])
    except Exception:
        mod = types.ModuleType(modname)
        sys.modules[modname] = mod
    for k, v in attrs.items():
        setattr(mod, k, v)


# smolagents: InferenceClientModel(...) -> your provider (ignores model_id/provider args)
try:
    import smolagents
    smolagents.InferenceClientModel = lambda *a, **k: llm.smol_model()
except ImportError:
    pass

# LlamaIndex: HuggingFaceInferenceAPI(...) -> your provider
_install("llama_index.llms.huggingface_api", HuggingFaceInferenceAPI=lambda *a, **k: llm.llama_llm())

# LangGraph/LangChain: ChatOpenAI(...) -> your provider (keeps temperature if given)
def _chat(*a, **k):
    kw = {"temperature": k["temperature"]} if "temperature" in k else {}
    return llm.langchain_chat(**kw)
_install("langchain_openai", ChatOpenAI=_chat)


# Unit 1 dummy agent: huggingface_hub.InferenceClient(...).chat.completions.create(...)
class _Completions:
    def create(self, messages, stream=False, extra_body=None, **kw):
        return llm.chat(messages, **kw)

class _InferenceClient:
    def __init__(self, *a, **k):
        self.chat = types.SimpleNamespace(completions=_Completions())

_install("huggingface_hub", InferenceClient=_InferenceClient)
print(f"[llm_shim] course model calls now use: {llm.PROVIDER} / {llm._cfg()[0]}")
