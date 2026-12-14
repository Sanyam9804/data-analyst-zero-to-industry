# Lesson 6: Text Functions (LEFT, MID, TRIM, TEXTJOIN, SUBSTITUTE and more)

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `06-text-functions.md`

## 1. Topic introduction
Cleaning names, codes and messy text is a daily job. These functions split, join, clean and convert text.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Extract text with LEFT, RIGHT, MID, FIND, SEARCH, LEN
- Clean with TRIM, CLEAN, SUBSTITUTE, REPLACE
- Change case with UPPER, LOWER, PROPER
- Join with CONCAT, CONCATENATE, TEXTJOIN and format with TEXT, VALUE

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
| Task | Function |
|---|---|
| first/last n characters | `LEFT(t,n)`, `RIGHT(t,n)` |
| middle | `MID(t, start, n)` |
| length | `LEN(t)` |
| position | `FIND(find, in)` (case-sensitive), `SEARCH` (not case-sensitive, wildcards ok) |
| remove extra spaces | `TRIM` (also collapses doubles); `CLEAN` removes non-printing characters |
| replace | `SUBSTITUTE(t, old, new, [n])` (by text), `REPLACE(t, start, n, new)` (by position) |
| case | `UPPER`, `LOWER`, `PROPER` |
| join | `CONCAT(a,b)`, `CONCATENATE` (old), `TEXTJOIN(delim, ignore_empty, range)` |
| format a value as text | `TEXT(value, "dd-mmm-yyyy")`, `TEXT(1234.5,"#,##0.00")` |
| text to number | `VALUE("1299")` |

Example: email local part: `=LEFT(N2, FIND("@",N2)-1)`.

## 5. Why it is important
Real-world data arrives with extra spaces, mixed case and codes glued together; clean text is a prerequisite for correct lookups and pivots.

## 6. Real-world business example
Customer names typed as '  aarav SHARMA ' become `=PROPER(TRIM(A2))` = 'Aarav Sharma'.

## 7. Syntax or formula
=LEFT(text, [num_chars])
=MID(text, start_num, num_chars)
=TEXTJOIN(delimiter, ignore_empty, text1, ...)
=SUBSTITUTE(text, old_text, new_text, [instance_num])

## 8. Step-by-step demonstration
**The code**

```text
=LEFT(Data!N2,FIND("@",Data!N2)-1)
=PROPER(TRIM("  aarav   SHARMA "))
=B2&" "&C2
=TEXTJOIN(", ",TRUE,B2:D2)
=TEXT(Data!I2,"mmm-yyyy")
```

**Line by line**

| Line | What it does |
|---|---|
| `=LEFT(Data!N2,FIND("@",Data!N2)-1)` | Everything before the @ sign in the email. |
| `=PROPER(TRIM("  aarav   SHARMA "))` | TRIM removes extra spaces; PROPER capitalises each word. |
| `=B2&" "&C2` | Full name using the & joiner. |
| `=TEXTJOIN(", ",TRUE,B2:D2)` | Join cells with a comma and skip blanks. |
| `=TEXT(Data!I2,"mmm-yyyy")` | Show the hire date as Jan-2022 text. |

## 9. Practical exercise
In `workbooks/01_Employee_Practice.xlsx` (sheet `Data`, rows 2-301): create a column with full name in format 'LAST, First' for each employee; then count employees whose email starts with the letter 'a'.

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
arjun.yadav1
Aarav Sharma
Arjun Yadav
Mar-2022
```

**Practical exercise - what your answer should produce:**

```text
48
```

## 11. Common mistakes
- Cleaning text but leaving formulas; paste values over the original before deleting source columns.
- Using FIND when the text may be missing (#VALUE!); wrap with IFERROR or use SEARCH carefully.
- Forgetting that dates/numbers converted with TEXT become text and cannot be summed.

## 12. Best practices
- Always TRIM keys before lookups.
- Do cleaning in a helper column, then paste values.
- Use TEXTJOIN instead of long & chains.

## 13. Beginner questions
1. What does TRIM do?
2. Which joins text with a delimiter and skips blanks?

## 14. Intermediate questions
1. FIND vs SEARCH?

## 15. Advanced questions
1. Extract the domain from an email.

## 16. Interview questions
1. How would you split 'Sharma, Aarav' into two columns?
2. How do you remove all hyphens from a phone number?

## 17. Detailed solutions
**Practical exercise**

```text
=C2&", "&B2
=COUNTIF(Data!$N$2:$N$301,"a*")
```
& joins text. The wildcard 'a*' means starts with a (not case sensitive).

**Beginner questions**

1. Removes leading, trailing and repeated inner spaces.
2. TEXTJOIN.

**Intermediate questions**

1. FIND is case-sensitive without wildcards; SEARCH is case-insensitive and allows wildcards.

**Advanced questions**

1. =MID(A2,FIND("@",A2)+1,LEN(A2))

**Interview questions**

1. Data > Text to Columns with comma delimiter, or LEFT/FIND and MID formulas, then TRIM.
2. =SUBSTITUTE(A2,"-","")

## 18. Completion checklist
- [ ] I can extract text with LEFT, RIGHT, MID, FIND, SEARCH, LEN
- [ ] I can clean with TRIM, CLEAN, SUBSTITUTE, REPLACE
- [ ] I can change case with UPPER, LOWER, PROPER
- [ ] I can join with CONCAT, CONCATENATE, TEXTJOIN and format with TEXT, VALUE
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
