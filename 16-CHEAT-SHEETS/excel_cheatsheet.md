# Excel Cheat Sheet
**Shortcuts:** Ctrl+T table | Ctrl+Shift+L filter | F4 cycle $ | Ctrl+; today | Alt+= autosum | Ctrl+Shift+Enter array (old Excel) | Alt+F5 refresh pivot
| Task | Formula |
|---|---|
| Total / average | `=SUM(r)` `=AVERAGE(r)` |
| Count numbers / non-empty / blanks | `=COUNT(r)` `=COUNTA(r)` `=COUNTBLANK(r)` |
| Conditional sum / count / average | `=SUMIFS(sum, r1, c1, r2, c2)` `=COUNTIFS(r1,c1,..)` `=AVERAGEIFS(avg, r1, c1)` |
| Lookup | `=XLOOKUP(key, keys, values, "n/a")` `=INDEX(vals, MATCH(key, keys, 0))` `=VLOOKUP(key, tbl, n, FALSE)` |
| Logic | `=IF(c, a, b)` `=IFS(c1,v1,c2,v2,TRUE,d)` `=AND()` `=OR()` `=IFERROR(x, alt)` `=IFNA(x, alt)` |
| Text | `=TRIM(PROPER(a))` `=LEFT(t,n)` `=MID(t,s,n)` `=SUBSTITUTE(t,old,new)` `=TEXTJOIN(", ",TRUE,r)` `=TEXT(d,"mmm-yyyy")` |
| Dates | `=EOMONTH(d,0)` `=EDATE(d,6)` `=DATEDIF(s,e,"Y")` `=NETWORKDAYS(s,e)` `=YEAR(d)` `=DATE(y,m,d)` |
| Stats | `=MEDIAN` `=STDEV.S` `=PERCENTILE.INC(r,.9)` `=QUARTILE.INC(r,1)` `=CORREL(x,y)` |
| Dynamic arrays | `=UNIQUE(r)` `=SORT(r)` `=FILTER(r, cond)` `=SEQUENCE(n)` `=LET(x, expr, calc)` |
| Date range sum | `=SUMIFS(v, d, ">="&start, d, "<"&end)` |
| Distinct count (classic) | `=SUMPRODUCT(1/COUNTIF(r,r))` |
**Cleaning:** TRIM, CLEAN, VALUE, Text to Columns, Remove Duplicates, Power Query (Data > Get Data). **Pivot:** Insert > PivotTable; slicers; calculated fields for ratios.
