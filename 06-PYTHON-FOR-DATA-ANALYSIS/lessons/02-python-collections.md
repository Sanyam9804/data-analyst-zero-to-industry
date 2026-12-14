# Lesson 2: Lists, Tuples, Sets and Dictionaries

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `02-python-collections.md`

## 1. Topic introduction
Collections hold many values together. Dictionaries and lists mirror rows and columns of data.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Use lists, tuples, sets and dicts
- Index, slice and update them
- Loop through collections
- Choose the right collection

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
| Type | Syntax | Ordered | Mutable | Duplicates | Use |
|---|---|---|---|---|---|
| list | `[1, 2, 3]` | yes | yes | yes | sequences of values |
| tuple | `(1, 2)` | yes | no | yes | fixed records |
| set | `{1, 2}` | no | yes | no | unique values, membership, set maths |
| dict | `{"a": 1}` | yes (insertion) | yes | keys unique | lookup by key, a record |

List methods: `append, extend, insert, remove, pop, sort, reverse, index, count`; `len(x)`, `sum(x)`, `min/max`. Slicing `x[1:4]`, `x[-1]`. Dict methods: `get(k, default)`, `keys(), values(), items()`, `update`. Sets: `a | b`, `a & b`, `a - b`.
A list of dicts is the natural format for JSON/API data and converts directly to a pandas DataFrame.

## 5. Why it is important
Cleaning (unique values), lookups (mappings) and API responses are all collection tasks.

## 6. Real-world business example
Mapping messy city names to clean ones with a dict.

## 7. Syntax or formula
lst = [10, 20]; lst.append(30)
d = {'north': 'North'}; d.get('south', 'Unknown')
set(lst) & {20, 99}

## 8. Step-by-step demonstration
**The code**

```python
regions = ['North', 'South', 'North', 'West', 'South']
unique = sorted(set(regions))
counts = {r: regions.count(r) for r in unique}
print(unique); print(counts)
fix = {'bombay': 'Mumbai', 'bangalore': 'Bengaluru'}
print(fix.get('bombay', 'unchanged'), fix.get('pune', 'unchanged'))
```

**Line by line**

| Line | What it does |
|---|---|
| `regions = ['North', 'South', 'North', 'West', 'South']` | A list with duplicates. |
| `unique = sorted(set(regions))` | set removes duplicates; sorted returns a list. |
| `counts = {r: regions.count(r) for r in unique}` | Dict comprehension: frequency table. |
| `print(unique); print(counts)` | Show both. |
| `fix = {'bombay': 'Mumbai', 'bangalore': 'Bengaluru'}` | A mapping dict. |
| `print(fix.get('bombay', 'unchanged'), fix.get('pune', 'unchanged'))` | get with default avoids KeyError. |

## 9. Practical exercise
From orders = [('A', 120), ('B', 80), ('A', 50), ('C', 200), ('B', 20)] build a dict of total amount per customer.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
['North', 'South', 'West']
{'North': 2, 'South': 2, 'West': 1}
Mumbai unchanged
```

**Practical exercise - what your answer should produce:**

```text
{'A': 170, 'B': 100, 'C': 200}
```

## 11. Common mistakes
- Modifying a list while looping over it.
- KeyError from missing dict keys.
- Assuming sets keep order.
- Confusing list.sort() (in place) with sorted().

## 12. Best practices
- Use dict.get.
- Use sets for membership tests.
- Keep records as dicts.

## 13. Beginner questions
1. How do you get the last item of a list?

## 14. Intermediate questions
1. Difference between list and tuple?

## 15. Advanced questions
1. Why use a set to dedupe?

## 16. Interview questions
1. When use a dict over a list?

## 17. Detailed solutions
**Practical exercise**

```python
orders = [('A', 120), ('B', 80), ('A', 50), ('C', 200), ('B', 20)]
totals = {}
for cust, amt in orders:
    totals[cust] = totals.get(cust, 0) + amt
print(totals)
```
get(key, 0) starts each total at zero.

**Beginner questions**

1. lst[-1].

**Intermediate questions**

1. Tuples are immutable.

**Advanced questions**

1. Sets hold unique values; membership tests are fast.

**Interview questions**

1. When you look things up by key.

## 18. Completion checklist
- [ ] I can use lists, tuples, sets and dicts
- [ ] I can index, slice and update them
- [ ] I can loop through collections
- [ ] I can choose the right collection
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
