# Lesson 1: Excel Fundamentals (Workbooks, Cells, References, Formatting)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `01-excel-fundamentals.md`

## 1. Topic introduction
Everything in Excel sits in a grid. Learn the vocabulary, how cell references work and how to enter, format and organise data properly before writing any formula.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Explain workbook, worksheet, row, column, cell and range
- Use relative, absolute and mixed references correctly
- Apply number and date formats
- Use paste special, freeze panes, sort and filter
- Convert a range into an Excel Table

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
- **Workbook** = the file (.xlsx). **Worksheet** = a tab. **Cell** = one box, named by column letter + row number (`B5`). **Range** = a block of cells (`B2:B5001`).
- **Data entry rules for analysts:** one header row; one column = one kind of data; no blank rows/columns inside data; no merged cells in data; no totals mixed with data.
- **Number formats** change how a value *looks*, not what it *is*. A date is really a serial number (1 = 1 Jan 1900). Text that looks like a number (left-aligned, green triangle) cannot be summed until converted.
- **References**
  - *Relative* `A1`: changes when you copy the formula.
  - *Absolute* `$A$1`: never changes. Press **F4** to toggle.
  - *Mixed* `$A1` or `A$1`: locks only the column or only the row. Essential for multiplication-table style formulas.
- **Paste Special** (Ctrl+Alt+V): paste values only (removes formulas), formats only, transpose, multiply.
- **Freeze panes** keeps headers visible. **Sort/Filter** reorder or hide rows without changing data.
- **Excel Table** (Ctrl+T): auto-expanding range with a name, banded rows, filter buttons and structured references like `tblSales[revenue]`.
- **Data validation** (Data > Data Validation) restricts input (dropdown lists). **Conditional formatting** colours cells by rules. **Remove Duplicates** and **Text to Columns** clean data (Data tab).

## 5. Why it is important
Over half of spreadsheet errors come from wrong references and messy layout, not from the formulas themselves.

## 6. Real-world business example
A finance analyst builds a price list: `=B2*(1+$F$1)` where F1 holds the GST rate. Copying the formula down keeps `$F$1` fixed while B2 moves to B3, B4...

## 7. Syntax or formula
Reference types:  A1 (relative)  |  $A$1 (absolute)  |  $A1 / A$1 (mixed)
Structured reference: tblSales[revenue]
Shortcuts: Ctrl+T table, Ctrl+Shift+L filter, F4 cycle references, Ctrl+; today's date

## 8. Step-by-step demonstration
**The code**

```text
=SUM(Data!$O$2:$O$5001)
=Data!O2*Data!M2
=Data!O2*$F$1
```

**Line by line**

| Line | What it does |
|---|---|
| `=SUM(Data!$O$2:$O$5001)` | Add revenue for all 5,000 sales lines; `$` locks the range so it stays the same if you copy the formula. |
| `=Data!O2*Data!M2` | A relative reference: copied one row down it becomes Data!O3*Data!M3. |
| `=Data!O2*$F$1` | Mixes a moving cell (O2) with a fixed assumption cell ($F$1). |

## 9. Practical exercise
Open `workbooks/02_Sales_Practice.xlsx` (sheet `Data`, rows 2-5001). (1) Freeze the top row. (2) In an empty cell write a formula that gives total revenue. (3) Put 18% GST rate in cell U1 and in column U (U2 downward) calculate GST = revenue x U1 using an absolute reference. (4) Total GST?

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
SUM of revenue = 12320730.0
```

**Practical exercise - what your answer should produce:**

```text
Total GST at 18% = 2217731.4
```

## 11. Common mistakes
- Hard-typing numbers (like 0.18) inside many formulas instead of one assumption cell.
- Merged cells inside a data range (breaks sorting, filtering and pivots).
- Forgetting `$` so a lookup range drifts when copied down.
- Typing numbers as text (e.g., '1,299 ' with a space).

## 12. Best practices
- Keep raw data on its own sheet and never edit it by hand.
- Turn data into an Excel Table before analysing.
- Name assumption cells and colour them (inputs blue, formulas black).
- Use F4 rather than typing $ manually.

## 13. Beginner questions
1. What does $A$1 mean?
2. What is the shortcut to create a Table?
3. Why freeze panes?

## 14. Intermediate questions
1. When would you use a mixed reference like $A2?
2. What does Paste Special > Values do?

## 15. Advanced questions
1. A date shows as 45000. What happened and how do you fix it?

## 16. Interview questions
1. Difference between relative and absolute references?
2. How do you keep data clean in Excel?

## 17. Detailed solutions
**Practical exercise**

```text
=SUM(Data!$O$2:$O$5001)
=O2*$U$1   (copy down; U1 = 0.18)
Total GST: =SUM(U2:U5001)
```
`$U$1` stays fixed while `O2` moves. Total GST = 18% of total revenue.

**Beginner questions**

1. An absolute reference to A1 that does not change when copied.
2. Ctrl+T.
3. So headers stay visible while scrolling.

**Intermediate questions**

1. When copying across columns but you want the column fixed (e.g., a rate table in column A).
2. Pastes results without formulas, so they do not change when the source changes.

**Advanced questions**

1. The cell is formatted General so the date serial number shows; apply a Date format (Ctrl+1).

**Interview questions**

1. Relative adjusts when copied; absolute is fixed with $ signs.
2. One header row, one data type per column, no merged cells or blanks, use Tables and data validation.

## 18. Completion checklist
- [ ] I can explain workbook, worksheet, row, column, cell and range
- [ ] I can use relative, absolute and mixed references correctly
- [ ] I can apply number and date formats
- [ ] I can use paste special, freeze panes, sort and filter
- [ ] I can convert a range into an Excel Table
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
