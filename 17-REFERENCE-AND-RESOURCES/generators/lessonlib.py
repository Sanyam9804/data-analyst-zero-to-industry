"""Lesson renderer: turns a lesson spec (dict) into a markdown file with the academy's
18-part teaching format. SQL and Python demos are EXECUTED while building, so the
'Expected output' sections are real output, not hand-typed guesses.

Spec keys (all strings unless noted):
  module (folder name), slug, title, intro, objectives[list], prereq, concept, importance,
  example (business example), syntax,
  demo = {"kind": "sql"|"python"|"excel"|"text", "lines": [(code_line, explanation), ...],
          "verify": python code (excel only: prints expected value), "expected": text (text/excel fallback)}
  exercise = {"task": str, "kind": "sql"|"python"|"excel"|"text", "solution": code/formula, "verify": py code, "expected": str, "explain": str}
  mistakes[list], practices[list],
  q_beg, q_int, q_adv, q_view = [(question, answer), ...]
"""
from __future__ import annotations

import os
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASETS = ROOT / "15-PRACTICE-LAB" / "datasets"
SCRATCH = Path(os.environ.get("ACADEMY_SCRATCH", "/private/tmp/claude-501/s/905607761114/scratchpad"))
PGENV = {**os.environ, "PATH": "/Library/PostgreSQL/18/bin:" + os.environ.get("PATH", ""),
         "PGHOST": os.environ.get("PGHOST", str(SCRATCH)), "PGPORT": os.environ.get("PGPORT", "55432"),
         "PGUSER": os.environ.get("PGUSER", "analyst")}
DB = os.environ.get("ACADEMY_DB", "shopsphere")
PREAMBLE = ("import pandas as pd, numpy as np\n"
            "pd.set_option('display.width', 200); pd.set_option('display.max_columns', 30)\n"
            f"D = r'{DATASETS}/'\n")

MAXLINES = 22
_RUN = SCRATCH / 'run'
_RUN.mkdir(parents=True, exist_ok=True)


def run_sql(sql: str) -> str:
    r = subprocess.run(["psql", "-d", DB, "-X", "-v", "ON_ERROR_STOP=1", "-P", "pager=off"], input="SET search_path TO shop;\n" + sql,
                       capture_output=True, text=True, env=PGENV, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"SQL FAILED:\n{sql}\n{r.stderr}")
    out = r.stdout.replace("SET\n", "", 1) if r.stdout.startswith("SET") else r.stdout
    return _trim(out.strip("\n"))


def run_py(code: str) -> str:
    r = subprocess.run([sys.executable, "-I", "-c", PREAMBLE + code], capture_output=True, text=True, timeout=300, cwd=str(_RUN))
    if r.returncode != 0:
        raise RuntimeError(f"PYTHON FAILED:\n{code}\n{r.stderr}")
    return _trim(r.stdout.strip("\n"))


def _trim(txt: str) -> str:
    lines = txt.splitlines()
    if len(lines) > MAXLINES:
        lines = lines[:MAXLINES] + [f"... ({len(lines) - MAXLINES} more lines not shown)"]
    return "\n".join(lines)


def execute(kind: str, code: str) -> str | None:
    if kind == "sql":
        return run_sql(code)
    if kind in ("python", "excel_verify"):
        return run_py(code)
    return None


def bullet(items):
    return "\n".join(f"- {i}" for i in items)


def qlist(items, start=1):
    return "\n".join(f"{n}. {q}" for n, (q, _a) in enumerate(items, start))


def render(spec: dict) -> str:
    demo = spec.get("demo") or {"kind": "text", "lines": []}
    kind = demo["kind"]
    lines = demo.get("lines", [])
    code = "\n".join(l for l, _ in lines)
    fence = {"sql": "sql", "python": "python", "excel": "text", "text": "text"}[kind]

    # step-by-step demonstration with line-by-line explanation
    if lines:
        step_rows = "\n".join(f"| `{c.replace('|', '\\|')}` | {e} |" for c, e in lines if c.strip())
        steps = (f"**The code**\n\n```{fence}\n{code}\n```\n\n**Line by line**\n\n| Line | What it does |\n|---|---|\n{step_rows}")
    else:
        steps = "\n".join(f"{i}. {s}" for i, s in enumerate(spec.get("steps", []), 1))
    if spec.get("steps") and lines:
        steps = "\n".join(f"{i}. {s}" for i, s in enumerate(spec["steps"], 1)) + "\n\n" + steps

    # expected output (real execution)
    out_parts = []
    if kind in ("sql", "python"):
        out_parts.append("Demo output (produced by actually running the code on the practice data):\n\n```text\n" + execute(kind, code) + "\n```")
    elif kind == "excel":
        v = demo.get("verify")
        res = run_py(v) if v else demo.get("expected", "")
        out_parts.append("Expected result (computed independently with Python on the same data):\n\n```text\n" + res + "\n```")
    elif demo.get("expected"):
        out_parts.append("```text\n" + demo["expected"] + "\n```")

    ex = spec.get("exercise") or {}
    ex_out = None
    if ex:
        ek = ex.get("kind", "text")
        if ek in ("sql", "python"):
            ex_out = execute(ek, ex["solution"])
        elif ek == "excel" and ex.get("verify"):
            ex_out = run_py(ex["verify"])
        else:
            ex_out = ex.get("expected")
        if ex_out:
            out_parts.append("**Practical exercise - what your answer should produce:**\n\n```text\n" + ex_out + "\n```")
    expected = "\n\n".join(out_parts) or "No numeric output for this concept lesson: your deliverable is the written answer to the exercise."

    # solutions
    sol = []
    if ex:
        efence = {"sql": "sql", "python": "python", "excel": "text"}.get(ex.get("kind", "text"), "text")
        sol.append("**Practical exercise**\n\n```" + efence + "\n" + ex["solution"] + "\n```\n" + (ex.get("explain", "") or ""))
    for label, key in (("Beginner", "q_beg"), ("Intermediate", "q_int"), ("Advanced", "q_adv"), ("Interview", "q_view")):
        items = spec.get(key, [])
        if items:
            sol.append(f"**{label} questions**\n\n" + "\n".join(f"{n}. {a}" for n, (_q, a) in enumerate(items, 1)))
    solutions = "\n\n".join(sol)

    checklist = "\n".join(f"- [ ] I can {o[0].lower() + o[1:] if o else o}" for o in spec["objectives"])
    checklist += ("\n- [ ] I completed the practical exercise on my own before reading the solution"
                  "\n- [ ] I answered the beginner and intermediate questions"
                  "\n- [ ] I can explain this topic out loud in under one minute"
                  "\n\n_This topic is marked complete in the tracker only after the practical exercise is done._")

    md = f"""# {spec['title']}

> Module: {spec['module']} | Lesson file: `{spec['slug']}.md`

## 1. Topic introduction
{spec['intro']}

## 2. Learning objectives
By the end of this lesson you will be able to:
{bullet(spec['objectives'])}

## 3. Prerequisites
{spec.get('prereq', 'None - this lesson starts from zero.')}

## 4. Concept explanation
{textwrap.dedent(spec['concept']).strip()}

## 5. Why it is important
{spec['importance']}

## 6. Real-world business example
{spec['example']}

## 7. Syntax or formula
{textwrap.dedent(spec['syntax']).strip()}

## 8. Step-by-step demonstration
{steps}

## 9. Practical exercise
{ex.get('task', 'Write a 5-line summary of this lesson in your own words and give one business example from a company you know.')}

## 10. Expected output
{expected}

## 11. Common mistakes
{bullet(spec['mistakes'])}

## 12. Best practices
{bullet(spec['practices'])}

## 13. Beginner questions
{qlist(spec.get('q_beg', []))}

## 14. Intermediate questions
{qlist(spec.get('q_int', []))}

## 15. Advanced questions
{qlist(spec.get('q_adv', []))}

## 16. Interview questions
{qlist(spec.get('q_view', []))}

## 17. Detailed solutions
{solutions}

## 18. Completion checklist
{checklist}
"""
    return md


def build_module(specs: list[dict], progress_log: list | None = None) -> list[tuple[str, str, str]]:
    """Write every lesson; return [(module, slug, title)] in order."""
    made = []
    for n, spec in enumerate(specs, 1):
        mod = ROOT / spec["module"] / "lessons"
        mod.mkdir(parents=True, exist_ok=True)
        slug = f"{n:02d}-{spec['slug']}" if not spec["slug"][:2].isdigit() else spec["slug"]
        spec = {**spec, "slug": slug}
        (mod / f"{slug}.md").write_text(render(spec), encoding="utf-8")
        made.append((spec["module"], slug, spec["title"]))
    return made


def write_index(module: str, title: str, blurb: str, made: list, extra: str = "") -> None:
    rows = "\n".join(f"{i}. [{t}](lessons/{s}.md)" for i, (_m, s, t) in enumerate(made, 1))
    (ROOT / module / "README.md").write_text(f"# {title}\n\n{blurb}\n\n## Lessons (follow in order)\n{rows}\n\n{extra}\n", encoding="utf-8")


def tracker_rows(made: list) -> str:
    return "\n".join(f"| {t} | [ ] | [ ] | | [ ] | | |" for _m, _s, t in made)


def update_tracker(fname: str, title: str, made: list, extra_rows: str = "") -> None:
    p = ROOT / fname
    p.write_text(f"""# {title}

A topic is complete only when its practical assessment is done. Tick boxes in this file (or use `15-PRACTICE-LAB/tracker/progress.py`).

| Topic / lesson | Lesson read | Exercises done | Correct | Assessment passed | Weak? | Next revision |
|---|---|---|---|---|---|---|
{tracker_rows(made)}
{extra_rows}

## Weak topics
-

## Revision schedule (spaced: day 1, 3, 7, 14, 30)
-
""", encoding="utf-8")


def mk(module, slug, title, intro, objectives, concept, importance, example, syntax, lines, task, sol, explain, mistakes, practices,
       qb, qi, qa, qv, kind="sql", ex_kind=None, prereq="Previous lesson in this module.", verify=None, ex_verify=None, expected=None):
    """Compact lesson constructor used by the module lesson files."""
    ex_kind = ex_kind or kind
    demo = dict(kind=kind, lines=lines, verify=verify, expected=expected)
    ex = dict(task=task, kind=ex_kind, solution=sol, explain=explain, verify=ex_verify, expected=None)
    return dict(module=module, slug=slug, title=title, intro=intro, objectives=objectives, prereq=prereq, concept=concept, importance=importance, example=example,
                syntax=syntax, demo=demo, exercise=ex, mistakes=mistakes, practices=practices, q_beg=qb, q_int=qi, q_adv=qa, q_view=qv)
