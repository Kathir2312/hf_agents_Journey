"""Adds a one-cell shim to the top of every notebook under notebooks/ (idempotent).
Run once:  python patch_notebooks.py        Undo: delete the first cell of a notebook."""
import json, glob
CELL = ["# --- local-model shim (added by patch_notebooks.py) ---\n",
        "import sys, pathlib\n",
        "_p = next(q/'00-model-connection' for q in [pathlib.Path.cwd(), *pathlib.Path.cwd().parents] if (q/'00-model-connection').exists())\n",
        "sys.path.insert(0, str(_p))\n",
        "import llm_shim"]
n = 0
for f in glob.glob("notebooks/**/*.ipynb", recursive=True):
    nb = json.load(open(f, encoding="utf-8"))
    if any(c.get("metadata", {}).get("llm_shim") for c in nb["cells"]):
        continue
    nb["cells"].insert(0, {"cell_type": "code", "execution_count": None, "metadata": {"llm_shim": True}, "outputs": [], "source": CELL})
    json.dump(nb, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n += 1
print("patched", n, "notebooks")
