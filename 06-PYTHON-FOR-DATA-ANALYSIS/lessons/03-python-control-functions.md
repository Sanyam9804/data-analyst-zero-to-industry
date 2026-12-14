# Lesson 3: Conditions, Loops, Functions and Comprehensions

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `03-python-control-functions.md`

## 1. Topic introduction
Control flow and functions let you automate repeated analysis steps.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Write if/elif/else
- Use for and while loops
- Write functions with parameters and return values
- Write list and dict comprehensions
- Use lambda, map and sorted with key

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- `if cond: ... elif cond: ... else: ...`. Loops: `for x in items:`, `for i, x in enumerate(items):`, `for k, v in d.items():`, `while cond:`; `break`, `continue`; `range(n)`.
- **Function:** `def name(arg1, arg2=default): ... return value`. Docstrings describe purpose. Keep functions small and pure.
- **Comprehensions:** `[x*2 for x in nums if x > 0]`, `{k: v for k, v in pairs}`.
- **lambda** = tiny anonymous function: `sorted(rows, key=lambda r: r['revenue'], reverse=True)`.
- **Scope:** variables inside functions are local.

## 5. Why it is important
Reusable functions turn a one-off script into a report you can rerun every month.

## 6. Real-world business example
A function `margin_pct(revenue, cost)` used across all analyses.

## 7. Syntax or formula
def f(x, y=1):
    return x + y
[ f(i) for i in range(3) if i != 1 ]

## 8. Step-by-step demonstration
**The code**

```python
def margin_pct(revenue, cost):
    if revenue == 0:
        return None
    return round(100 * (revenue - cost) / revenue, 1)
rows = [(1000, 700), (0, 0), (500, 450)]
print([margin_pct(r, c) for r, c in rows])
```

**Line by line**

| Line | What it does |
|---|---|
| `def margin_pct(revenue, cost):` | Define a function with two inputs. |
| `    if revenue == 0:` | Guard against division by zero. |
| `        return None` | Return nothing meaningful. |
| `    return round(100 * (revenue - cost) / revenue, 1)` | Return the percentage. |
| `rows = [(1000, 700), (0, 0), (500, 450)]` | Test data. |
| `print([margin_pct(r, c) for r, c in rows])` | List comprehension calling the function. |

## 9. Practical exercise
Write a function `band(salary)` returning 'High' (>=100000), 'Mid' (>=50000) or 'Low', then apply it to [30000, 75000, 120000].

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
[30.0, None, 10.0]
```

**Practical exercise - what your answer should produce:**

```text
['Low', 'Mid', 'High']
```

## 11. Common mistakes
- Forgetting return (function gives None).
- Mutable default arguments.
- Off-by-one with range.
- Infinite while loops.

## 12. Best practices
- Docstrings.
- One purpose per function.
- Prefer comprehensions for simple transforms.

## 13. Beginner questions
1. What does range(3) produce?

## 14. Intermediate questions
1. What is a lambda?

## 15. Advanced questions
1. Why avoid mutable default arguments?

## 16. Interview questions
1. Write a function to compute AOV.

## 17. Detailed solutions
**Practical exercise**

```python
def band(salary):
    if salary >= 100000:
        return 'High'
    elif salary >= 50000:
        return 'Mid'
    return 'Low'
print([band(s) for s in [30000, 75000, 120000]])
```
Check the highest threshold first.

**Beginner questions**

1. 0, 1, 2.

**Intermediate questions**

1. A one-line anonymous function.

**Advanced questions**

1. The same list/dict is reused across calls.

**Interview questions**

1. def aov(revenue, orders): return revenue / orders if orders else None

## 18. Completion checklist
- [ ] I can write if/elif/else
- [ ] I can use for and while loops
- [ ] I can write functions with parameters and return values
- [ ] I can write list and dict comprehensions
- [ ] I can use lambda, map and sorted with key
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
