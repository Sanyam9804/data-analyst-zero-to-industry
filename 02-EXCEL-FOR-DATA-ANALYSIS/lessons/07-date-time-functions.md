# Lesson 7: Date and Time Functions

> Module: 02-EXCEL-FOR-DATA-ANALYSIS | Lesson file: `07-date-time-functions.md`

## 1. Topic introduction
Dates drive trend analysis. Learn how Excel stores dates and how to extract parts, add months, measure durations and count working days.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Explain dates as serial numbers
- Use TODAY, NOW, DATE, DAY, MONTH, YEAR
- Use DATEDIF, YEARFRAC, EDATE, EOMONTH
- Use NETWORKDAYS, WORKDAY, WEEKDAY

## 3. Prerequisites
Lesson 1 of this module (or basic computer skills).

## 4. Concept explanation
Excel stores a date as a number of days since 1-Jan-1900 and time as a fraction of a day.
- `TODAY()`, `NOW()` change every day (volatile): avoid in historical reports; use a fixed as-of date cell.
- `DATE(y,m,d)` builds a date; `YEAR/MONTH/DAY` split one.
- `DATEDIF(start,end,"Y"|"M"|"D"|"YM"|"MD")` whole years/months/days between dates (hidden function but works).
- `YEARFRAC(start,end)` fractional years (tenure).
- `EDATE(date, n)` same day n months later; `EOMONTH(date, n)` last day of the month n months away.
- `NETWORKDAYS(start,end,[holidays])` working days; `WORKDAY(start, n, [holidays])` date after n working days.
- `WEEKDAY(date, 2)` returns 1=Monday ... 7=Sunday.

## 5. Why it is important
Monthly/quarterly trends, ageing, tenure, SLA days and cohort analysis all depend on correct date logic.

## 6. Real-world business example
HR tenure: `=DATEDIF(hire_date, DATE(2025,12,31), "Y")` = completed years of service as of year end.

## 7. Syntax or formula
=DATEDIF(start_date, end_date, unit)
=EOMONTH(start_date, months)
=NETWORKDAYS(start_date, end_date, [holidays])

## 8. Step-by-step demonstration
**The code**

```text
=DATEDIF(Data!I2,DATE(2025,12,31),"Y")
=YEARFRAC(Data!I2,DATE(2025,12,31))
=EOMONTH(Data!I2,0)
=EDATE(Data!I2,6)
=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31))
```

**Line by line**

| Line | What it does |
|---|---|
| `=DATEDIF(Data!I2,DATE(2025,12,31),"Y")` | Completed years from hire date to 31-Dec-2025. |
| `=YEARFRAC(Data!I2,DATE(2025,12,31))` | Tenure in fractional years. |
| `=EOMONTH(Data!I2,0)` | Last day of the hire month. |
| `=EDATE(Data!I2,6)` | Date 6 months after hiring (probation end). |
| `=NETWORKDAYS(DATE(2025,12,1),DATE(2025,12,31))` | Working days (Mon-Fri) in December 2025. |

## 9. Practical exercise
Using today's lesson, calculate the number of working days between 1-Jan-2025 and 31-Dec-2025, and the date 30 working days after 1-Oct-2025 (no holidays).

## 10. Expected output
Expected result (computed independently with Python on the same data):

```text
3
23
```

**Practical exercise - what your answer should produce:**

```text
261
2025-11-12
```

## 11. Common mistakes
- Typing dates as text ('1.12.25') that Excel cannot read.
- Using TODAY() in a report that must reproduce last month's numbers.
- Subtracting dates and getting a date format instead of a number (format the result as General).
- Mixing d/m/y and m/d/y regional formats.

## 12. Best practices
- Store dates as real dates; build them with DATE().
- Use EOMONTH for month ends instead of hard-coding 30/31.
- Create a month column (`=EOMONTH(date,-1)+1`) for pivots.

## 13. Beginner questions
1. How does Excel store a date?
2. Which function returns the last day of a month?

## 14. Intermediate questions
1. How do you calculate age in completed years?

## 15. Advanced questions
1. Why can DATEDIF return #NUM!?

## 16. Interview questions
1. NETWORKDAYS vs a simple subtraction?

## 17. Detailed solutions
**Practical exercise**

```text
=NETWORKDAYS(DATE(2025,1,1),DATE(2025,12,31))
=WORKDAY(DATE(2025,10,1),30)
```
NETWORKDAYS counts both end dates. WORKDAY skips Saturdays and Sundays.

**Beginner questions**

1. As a serial number of days since 1 Jan 1900.
2. EOMONTH.

**Intermediate questions**

1. =DATEDIF(birth_date, TODAY(), "Y")

**Advanced questions**

1. When start_date is after end_date.

**Interview questions**

1. NETWORKDAYS excludes weekends (and holidays you list); subtraction counts all days.

## 18. Completion checklist
- [ ] I can explain dates as serial numbers
- [ ] I can use TODAY, NOW, DATE, DAY, MONTH, YEAR
- [ ] I can use DATEDIF, YEARFRAC, EDATE, EOMONTH
- [ ] I can use NETWORKDAYS, WORKDAY, WEEKDAY
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
