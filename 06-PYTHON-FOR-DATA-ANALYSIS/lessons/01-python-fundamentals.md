# Lesson 1: Python Fundamentals (Variables, Types, Operators, Strings)

> Module: 06-PYTHON-FOR-DATA-ANALYSIS | Lesson file: `01-python-fundamentals.md`

## 1. Topic introduction
Learn only the Python an analyst needs first: storing values, doing arithmetic and working with text.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Create variables and identify int, float, str, bool, None
- Use arithmetic, comparison and logical operators
- Format and manipulate strings
- Read error messages

## 3. Prerequisites
None.

## 4. Concept explanation
- **Variable:** a name pointing to a value: `revenue = 1250.5`. Names use letters, digits, underscores; case-sensitive; no spaces.
- **Types:** `int` (7), `float` (7.5), `str` ("Pune"), `bool` (True/False), `NoneType` (None = nothing). `type(x)` shows it; convert with `int()`, `float()`, `str()`.
- **Operators:** `+ - * /` (always float), `//` floor division, `%` remainder, `**` power; comparisons `== != < > <= >=`; logic `and or not`; membership `in`.
- **Strings:** `"abc".upper()`, `.lower()`, `.strip()`, `.replace(a,b)`, `.split(",")`, slicing `s[0:3]`, f-strings `f"Revenue: {rev:,.2f}"`.
- Python counts from 0. Indentation (4 spaces) defines blocks.

## 5. Why it is important
Every later step (pandas, SQL strings, automation) builds on these basics.

## 6. Real-world business example
Build a dynamic report title: f"Sales report for {region} - {year}".

## 7. Syntax or formula
x = 10; y = 3
x / y   # 3.333
x // y  # 3
x % y   # 1
f"{value:,.2f}"

## 8. Step-by-step demonstration
**The code**

```python
revenue = 1250.5
orders = 25
aov = revenue / orders
region = '  north '
clean = region.strip().title()
print(f'{clean}: AOV Rs. {aov:,.2f} from {orders} orders')
print(type(aov), type(orders), type(clean))
```

**Line by line**

| Line | What it does |
|---|---|
| `revenue = 1250.5` | A float variable. |
| `orders = 25` | An integer. |
| `aov = revenue / orders` | Division gives a float (50.02). |
| `region = '  north '` | A string with spaces and lower case. |
| `clean = region.strip().title()` | Remove spaces, capitalise: 'North'. |
| `print(f'{clean}: AOV Rs. {aov:,.2f} from {orders} orders')` | f-string with number formatting. |
| `print(type(aov), type(orders), type(clean))` | Check the types. |

## 9. Practical exercise
Given price = 499, qty = 3, discount_pct = 15: compute revenue after discount and print `Revenue: Rs. 1,272.45`.

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
North: AOV Rs. 50.02 from 25 orders
<class 'float'> <class 'int'> <class 'str'>
```

**Practical exercise - what your answer should produce:**

```text
Revenue: Rs. 1,272.45
```

## 11. Common mistakes
- Using = instead of ==.
- Mixing int and str: '5' + 3.
- Forgetting that / returns float.
- Indentation errors.

## 12. Best practices
- Meaningful variable names (snake_case).
- Use f-strings.
- Print intermediate values while debugging.

## 13. Beginner questions
1. What type is 7/2?
2. What does % do?

## 14. Intermediate questions
1. How do you remove spaces from both ends?

## 15. Advanced questions
1. Why is '10' + 5 an error?

## 16. Interview questions
1. Is Python case sensitive?

## 17. Detailed solutions
**Practical exercise**

```python
price, qty, discount_pct = 499, 3, 15
rev = price * qty * (1 - discount_pct / 100)
print(f'Revenue: Rs. {rev:,.2f}')
```
Percent -> fraction (divide by 100); f-string formats with commas.

**Beginner questions**

1. float (3.5).
2. Remainder.

**Intermediate questions**

1. text.strip().

**Advanced questions**

1. Cannot add str and int; convert with int('10') + 5.

**Interview questions**

1. Yes: Revenue and revenue are different names.

## 18. Completion checklist
- [ ] I can create variables and identify int, float, str, bool, None
- [ ] I can use arithmetic, comparison and logical operators
- [ ] I can format and manipulate strings
- [ ] I can read error messages
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
