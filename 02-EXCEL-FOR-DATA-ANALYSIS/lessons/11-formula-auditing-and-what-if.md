# Lesson 11: Formula Auditing and What-If Analysis

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `11-formula-auditing-and-what-if.md`

## 1. Topic introduction
Trust but verify: tools to trace errors, check logic and test scenarios, including Goal Seek, Data Tables and Scenario Manager.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Trace precedents and dependents
- Use Evaluate Formula and error checking
- Interpret common errors (#N/A, #REF!, #VALUE!, #DIV/0!, #NAME?)
- Run Goal Seek, one- and two-variable Data Tables, Scenario Manager

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
**Formulas > Formula Auditing:** *Trace Precedents/Dependents* (arrows), *Show Formulas* (Ctrl+`), *Evaluate Formula* (step through), *Error Checking*, *Watch Window* (monitor key cells).

| Error | Usual cause |
|---|---|
| `#N/A` | lookup value not found |
| `#REF!` | deleted/invalid reference |
| `#VALUE!` | wrong data type (text in maths) or mismatched ranges |
| `#DIV/0!` | divide by zero or blank |
| `#NAME?` | misspelled function/name |
| `#SPILL!` | blocked dynamic array |

**What-If Analysis (Data tab):**
- **Goal Seek:** find the input that makes a formula hit a target (what discount gives Rs. 20 lakh profit?).
- **Data Table:** one or two inputs vs. result grid (profit at different prices and volumes).
- **Scenario Manager:** save named scenarios (Best/Base/Worst) and compare in a summary.

## 5. Why it is important
Spreadsheet errors cause real losses; auditing skills show seniority, and what-if analysis supports planning conversations.

## 6. Real-world business example
Finance model: Goal Seek to find the break-even revenue where operating profit = 0.

## 7. Syntax or formula
Data > What-If Analysis > Goal Seek: Set cell = formula cell, To value = target, By changing = input cell

## 8. Step-by-step demonstration
**The code**

```text
Cell B1 = 1000000 (revenue), B2 = 0.34 (gross margin), B3 = 400000 (fixed costs), B4 = =B1*B2-B3
Data > What-If > Goal Seek: Set B4 to 0 by changing B1
Result: B1 becomes 1176470.59
```

**Line by line**

| Line | What it does |
|---|---|
| `Cell B1 = 1000000 (revenue), B2 = 0.34 (gross margin), B3 = 400000 (fixed costs), B4 = =B1*B2-B3` | Tiny profit model. Profit = 340000 - 400000 = -60000. |
| `Data > What-If > Goal Seek: Set B4 to 0 by changing B1` | Excel finds the revenue where profit is zero. |
| `Result: B1 becomes 1176470.59` | Break-even revenue = fixed costs / margin = 400000/0.34. |

## 9. Practical exercise
Build the model above for the Financial dataset: use 2025 fixed costs (salaries + rent) and gross margin% and Goal Seek the break-even revenue. Compare with the formula-based answer (Excel question 'Break-even revenue for 2025').

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
1176470.59
```

**Practical exercise - what your answer should produce:**

```text
81122466
```

## 11. Common mistakes
- Hard-coded numbers hidden inside formulas.
- Hiding errors with IFERROR instead of fixing the cause.
- Goal Seek on a cell that is a formula (must change a constant input).

## 12. Best practices
- Separate Inputs, Calculations and Outputs.
- Add check cells (totals reconcile).
- Colour code inputs.
- Peer-review key models.

## 13. Beginner questions
1. What does #N/A mean?

## 14. Intermediate questions
1. When use Goal Seek vs Data Table?

## 15. Advanced questions
1. Your total differs from the source by 12 rupees. How do you investigate?

## 16. Interview questions
1. How do you make sure a model is correct?

## 17. Detailed solutions
**Practical exercise**

```text
Break-even = fixed costs / gross margin %. Goal Seek should converge to the same number.
```
If both agree, your model logic is audited.

**Beginner questions**

1. A lookup could not find the value.

**Intermediate questions**

1. Goal Seek finds one input for a target; a Data Table shows results across many inputs.

**Advanced questions**

1. Reconcile by category with SUMIFS, check filtered/hidden rows, text-numbers, duplicates, rounding, and use Trace Precedents.

**Interview questions**

1. Check totals reconcile, test edge cases, trace precedents, peer review, document assumptions.

## 18. Completion checklist
- [ ] I can trace precedents and dependents
- [ ] I can use Evaluate Formula and error checking
- [ ] I can interpret common errors (#N/A, #REF!, #VALUE!, #DIV/0!, #NAME?)
- [ ] I can run Goal Seek, one- and two-variable Data Tables, Scenario Manager
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
