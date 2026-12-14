"""Tiny notebook builder + executor (validates that notebooks run top to bottom)."""
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbconvert.preprocessors import ExecutePreprocessor
from pathlib import Path

def build(path: Path, cells, execute=True):
    nb = new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    for kind, text in cells:
        nb.cells.append(new_markdown_cell(text.strip()) if kind == "md" else new_code_cell(text.strip()))
    path.parent.mkdir(parents=True, exist_ok=True)
    if execute:
        ExecutePreprocessor(timeout=600, kernel_name="python3").preprocess(nb, {"metadata": {"path": str(path.parent)}})
    nbformat.write(nb, path)
    return nb

def has_errors(nb):
    return [c for c in nb.cells if c.cell_type == "code" and any(o.get("output_type") == "error" for o in c.get("outputs", []))]
