# Lesson 4: Exceptions, File Handling, Modules and OOP Basics

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `04-python-files-errors-oop.md`

## 1. Topic introduction
Make scripts robust, read and write files, reuse code and understand classes.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Handle errors with try/except
- Read and write text, CSV and JSON files
- Import modules and write your own
- Define a simple class

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- **Exceptions:** `try: ... except ValueError as e: ... else: ... finally: ...`. Raise with `raise ValueError("message")`.
- **Files:** `with open(path, 'r', encoding='utf-8') as f: text = f.read()`. `csv` and `json` modules; `pathlib.Path` for paths.
- **Modules:** `import math`, `from pathlib import Path`; your own file `utils.py` can be imported. Install packages with `pip install pandas`.
- **OOP:** a class bundles data and functions: 
```python
class Order:
    def __init__(self, amount, status):
        self.amount = amount; self.status = status
    def is_valid(self):
        return self.status != 'Cancelled'
```
Analysts mostly *use* classes (DataFrame, Series); writing simple ones helps with pipelines.

## 5. Why it is important
Real data files are messy; code must not crash on one bad row.

## 6. Real-world business example
Skip unreadable rows, log them, continue.

## 7. Syntax or formula
try:
    ...
except Exception as e:
    print(e)
with open('f.txt') as f: ...

## 8. Step-by-step demonstration
**The code**

```python
import json
raw = '{"order_id": 1, "amount": "1,299"}'
rec = json.loads(raw)
try:
    amt = float(rec['amount'].replace(',', ''))
except (ValueError, KeyError) as e:
    amt = None; print('bad amount', e)
print(rec['order_id'], amt)
```

**Line by line**

| Line | What it does |
|---|---|
| `import json` | Standard library module. |
| `raw = '{"order_id": 1, "amount": "1,299"}'` | A JSON string with a text amount. |
| `rec = json.loads(raw)` | Parse JSON into a dict. |
| `try:` | Start protected block. |
| `    amt = float(rec['amount'].replace(',', ''))` | Remove the comma and convert. |
| `except (ValueError, KeyError) as e:` | Catch expected problems only. |
| `    amt = None; print('bad amount', e)` | Handle gracefully. |
| `print(rec['order_id'], amt)` | Prints 1 1299.0. |

## 9. Practical exercise
Write a function `safe_float(text)` that returns float(text) or None when conversion fails; test with ['10', '1,200', 'abc'].

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
1 1299.0
```

**Practical exercise - what your answer should produce:**

```text
[10.0, 1200.0, None]
```

## 11. Common mistakes
- Bare except hiding bugs.
- Not closing files (use with).
- Hard-coded absolute paths.
- Forgetting encoding.

## 12. Best practices
- Use pathlib.
- Log errors with counts.
- Catch specific exceptions.

## 13. Beginner questions
1. What does with open() do?

## 14. Intermediate questions
1. try/except use?

## 15. Advanced questions
1. When is a class useful?

## 16. Interview questions
1. What is a module?

## 17. Detailed solutions
**Practical exercise**

```python
def safe_float(t):
    try:
        return float(str(t).replace(',', ''))
    except ValueError:
        return None
print([safe_float(x) for x in ['10', '1,200', 'abc']])
```
Catches only ValueError.

**Beginner questions**

1. Opens a file and closes it automatically.

**Intermediate questions**

1. Handle runtime errors without crashing.

**Advanced questions**

1. To group state and behaviour, e.g., a reusable report generator.

**Interview questions**

1. A Python file whose names you can import.

## 18. Completion checklist
- [ ] I can handle errors with try/except
- [ ] I can read and write text, CSV and JSON files
- [ ] I can import modules and write your own
- [ ] I can define a simple class
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
