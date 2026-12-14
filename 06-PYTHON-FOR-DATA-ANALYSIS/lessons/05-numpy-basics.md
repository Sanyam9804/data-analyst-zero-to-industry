# Lesson 5: NumPy (Arrays, Indexing, Broadcasting, Aggregations)

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `05-numpy-basics.md`

## 1. Topic introduction
NumPy provides fast arrays, the foundation of pandas and scientific Python.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create arrays
- Index, slice and reshape
- Apply vectorised maths and broadcasting
- Aggregate and compute statistics

## 3. Prerequisites
Previous lesson.

## 4. Concept explanation
- Create: `np.array([1,2,3])`, `np.arange(0,10,2)`, `np.linspace(0,1,5)`, `np.zeros((2,3))`, `np.ones`, `np.random.default_rng(42).normal(...)`.
- Attributes: `.shape`, `.dtype`, `.ndim`, `.size`. Reshape: `a.reshape(2,3)`, `a.T`.
- Indexing: `a[0]`, `a[1,2]`, slices `a[:, 0]`, boolean masks `a[a > 5]`.
- **Vectorisation:** `a * 2`, `a + b` operate element-wise without loops (fast).
- **Broadcasting:** arrays of different shapes combine if dimensions are compatible: `(3,3) + (3,)` adds the row to every row.
- Aggregations: `sum, mean, median, std, var, min, max, percentile, cumsum`, with `axis=0` (columns) or `axis=1` (rows). `np.where(cond, a, b)` = vectorised IF.

## 5. Why it is important
pandas columns are NumPy arrays; vectorised thinking replaces slow loops.

## 6. Real-world business example
Compute margin for 20,000 rows in one line.

## 7. Syntax or formula
np.where(a > 0, 'pos', 'neg')
a.mean(axis=0)

## 8. Step-by-step demonstration
**The code**

```python
import numpy as np
price = np.array([100, 250, 400, 80])
qty = np.array([3, 1, 2, 10])
rev = price * qty
print(rev, rev.sum(), rev.mean())
print(np.where(rev > 500, 'big', 'small'))
m = np.arange(6).reshape(2, 3)
print(m.sum(axis=0), m.sum(axis=1))
```

**Line by line**

| Line | What it does |
|---|---|
| `import numpy as np` | Import NumPy. |
| `price = np.array([100, 250, 400, 80])` | Prices. |
| `qty = np.array([3, 1, 2, 10])` | Quantities. |
| `rev = price * qty` | Element-wise multiply: no loop. |
| `print(rev, rev.sum(), rev.mean())` | Array, total and mean. |
| `print(np.where(rev > 500, 'big', 'small'))` | Vectorised IF. |
| `m = np.arange(6).reshape(2, 3)` | 2x3 matrix. |
| `print(m.sum(axis=0), m.sum(axis=1))` | Column sums and row sums. |

## 9. Practical exercise
Given scores = np.array([62, 75, 88, 45, 93, 70]), standardise to z-scores and report how many are above 1 SD.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
[300 250 800 800] 2150 537.5
['small' 'small' 'big' 'big']
[3 5 7] [ 3 12]
```

**Practical exercise - what your answer should produce:**

```text
[-0.63  0.18  0.99 -1.7   1.3  -0.14] 1
```

## 11. Common mistakes
- Using Python loops on big arrays.
- Mixing shapes incorrectly.
- Forgetting the axis argument.

## 12. Best practices
- Prefer vectorised operations.
- Check .shape often.

## 13. Beginner questions
1. What does arr.shape return?

## 14. Intermediate questions
1. What is broadcasting?

## 15. Advanced questions
1. axis=0 vs axis=1?

## 16. Interview questions
1. Why is NumPy fast?

## 17. Detailed solutions
**Practical exercise**

```python
import numpy as np
s = np.array([62, 75, 88, 45, 93, 70])
z = (s - s.mean()) / s.std()
print(z.round(2), (z > 1).sum())
```
Vectorised z = (x-mean)/std.

**Beginner questions**

1. A tuple of dimensions.

**Intermediate questions**

1. Automatic expansion of smaller arrays to match larger shapes in operations.

**Advanced questions**

1. 0 = down the rows (per column); 1 = across columns (per row).

**Interview questions**

1. Contiguous typed memory and C-level vectorised loops.

## 18. Completion checklist
- [ ] I can create arrays
- [ ] I can index, slice and reshape
- [ ] I can apply vectorised maths and broadcasting
- [ ] I can aggregate and compute statistics
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
