"""
One file that connects the whole Hugging Face Agents Course to ANY model.

Pick a provider in .env (LLM_PROVIDER=anthropic|openrouter|huggingface|ollama),
then every lesson's model line becomes one of:

    from llm import smol_model, llama_llm, langchain_chat, chat

    smol_model()        -> replaces InferenceClientModel(...)            (smolagents, Units 1-4)
    llama_llm()         -> replaces HuggingFaceInferenceAPI(...)          (LlamaIndex, Unit 2.2 / 3)
    langchain_chat()    -> replaces ChatOpenAI(...) / ChatHuggingFace     (LangGraph, Unit 2.3 / 3)
    chat(messages, ...) -> replaces InferenceClient(...).chat.completions (Unit 1 dummy agent)
"""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass

PROVIDER = os.environ.get("LLM_PROVIDER", "anthropic").lower()
VALID = ("anthropic", "openrouter", "huggingface", "ollama")
if PROVIDER not in VALID:
    raise SystemExit(f"LLM_PROVIDER must be one of {VALID}, got {PROVIDER!r}")


def _need(name):
    v = os.environ.get(name, "").strip()
    if not v:
        raise SystemExit(f"Missing {name}. Set it in .env (provider={PROVIDER}). See 00-model-connection/README.md")
    return v


def _cfg():
    """Return (litellm_model_id, api_key, api_base, plain_model_name)."""
    if PROVIDER == "anthropic":
        m = os.environ.get("ANTHROPIC_MODEL", "claude-haiku-5-5")
        return f"anthropic/{m}", _need("ANTHROPIC_API_KEY"), None, m
    if PROVIDER == "openrouter":
        m = _need("OPENROUTER_MODEL")
        return f"openrouter/{m}", _need("OPENROUTER_API_KEY"), "https://openrouter.ai/api/v1", m
    if PROVIDER == "huggingface":
        m = os.environ.get("HF_MODEL", "Qwen/Qwen2.5-Coder-32B-Instruct")
        return f"huggingface/{m}", _need("HF_TOKEN"), None, m
    m = os.environ.get("OLLAMA_MODEL", "qwen2.5:7b")
    return f"ollama_chat/{m}", None, os.environ.get("OLLAMA_BASE", "http://127.0.0.1:11434"), m


# ---------- Raw chat (Unit 1 "Dummy Agent Library") ----------
def chat(messages, max_tokens=1024, stop=None, **kw):
    """OpenAI-shaped response: chat(...).choices[0].message.content"""
    import litellm
    model, key, base, _ = _cfg()
    args = dict(model=model, messages=messages, max_tokens=max_tokens, **kw)
    if stop:
        args["stop"] = stop
    if key:
        args["api_key"] = key
    if base:
        args["api_base"] = base
    return litellm.completion(**args)


def say(prompt, system=None, **kw):
    """Convenience: one prompt in, text out."""
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    return chat(msgs, **kw).choices[0].message.content


# ---------- smolagents (Units 1, 2.1, 3, 4, bonus 2) ----------
def smol_model(**kw):
    model, key, base, plain = _cfg()
    if PROVIDER == "huggingface":
        from smolagents import InferenceClientModel
        return InferenceClientModel(model_id=plain, token=key, **kw)
    from smolagents import LiteLLMModel
    args = dict(model_id=model, **kw)
    if key:
        args["api_key"] = key
    if base:
        args["api_base"] = base
    if PROVIDER == "ollama":
        args.setdefault("num_ctx", 8192)  # same setting the course's Ollama step uses
    return LiteLLMModel(**args)


# ---------- LlamaIndex (Unit 2.2, Unit 3 LlamaIndex tabs) ----------
def llama_llm(**kw):
    model, key, base, plain = _cfg()
    if PROVIDER == "anthropic":
        from llama_index.llms.anthropic import Anthropic
        return Anthropic(model=plain, api_key=key, **kw)
    if PROVIDER == "openrouter":
        from llama_index.llms.openai_like import OpenAILike
        return OpenAILike(model=plain, api_key=key, api_base=base, is_chat_model=True, is_function_calling_model=True, **kw)
    if PROVIDER == "huggingface":
        from llama_index.llms.huggingface_api import HuggingFaceInferenceAPI
        return HuggingFaceInferenceAPI(model_name=plain, token=key, **kw)
    from llama_index.llms.ollama import Ollama
    return Ollama(model=plain, base_url=base, request_timeout=120.0, **kw)


# ---------- LangChain / LangGraph (Unit 2.3, Unit 3 LangGraph tabs) ----------
def langchain_chat(**kw):
    model, key, base, plain = _cfg()
    if PROVIDER == "anthropic":
        from langchain_anthropic import ChatAnthropic
        return ChatAnthropic(model=plain, api_key=key, **kw)
    if PROVIDER == "openrouter":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=plain, api_key=key, base_url=base, **kw)
    if PROVIDER == "huggingface":
        from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
        return ChatHuggingFace(llm=HuggingFaceEndpoint(repo_id=plain, huggingfacehub_api_token=key), verbose=True)
    from langchain_ollama import ChatOllama
    return ChatOllama(model=plain, base_url=base, **kw)
