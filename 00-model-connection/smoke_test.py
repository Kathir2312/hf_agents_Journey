"""Run this FIRST. If it prints a reply, your setup problem is solved.
    python smoke_test.py            # raw call
    python smoke_test.py --agent    # also run a tiny smolagents CodeAgent
"""
import sys
from llm import PROVIDER, _cfg, say, smol_model

print(f"provider = {PROVIDER}   model = {_cfg()[0]}")
print("1) raw call ...")
print("   ->", say("Reply with exactly: setup works", max_tokens=20))

if "--agent" in sys.argv:
    from smolagents import CodeAgent
    print("2) smolagents CodeAgent ...")
    agent = CodeAgent(tools=[], model=smol_model())
    print("   ->", agent.run("What is 17 * 23? Use python and give the number."))
print("OK")
