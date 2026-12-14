# Python Interview Questions (14)

For each question: difficulty, ideal answer, simple explanation, practical example, follow-ups, common mistakes. Practise answering OUT LOUD first. Code results were produced by running the code on the practice data.

## Python Q1. List vs tuple vs set vs dictionary?
**Difficulty:** Easy

**Ideal answer:** List: ordered mutable; tuple: ordered immutable; set: unordered unique; dict: key-value mapping with unique keys.

**Simple explanation:** Choose by order, change and uniqueness.

**Practical example:** set() removes duplicate city names; dict maps old to new labels.

```python
print(sorted(set(['b','a','b'])), {'x':1}.get('y','missing'))
```
Result (executed):
```text
['a', 'b'] missing
```

**Follow-up questions:**
- Which is fastest for membership tests?
- Can a list be a dict key?

**Common mistakes:** Mutating a list while iterating.

## Python Q2. What is a list comprehension?
**Difficulty:** Easy

**Ideal answer:** A compact way to build a list: [expr for item in iterable if condition].

**Simple explanation:** A one-line loop that builds a list.

**Practical example:** [x*2 for x in nums if x > 0]

```python
print([x*x for x in range(6) if x % 2 == 0])
```
Result (executed):
```text
[0, 4, 16]
```

**Follow-up questions:**
- Dict comprehension?
- When is a loop clearer?

**Common mistakes:** Over-complicated nested comprehensions.

## Python Q3. How do you handle missing values in pandas?
**Difficulty:** Medium

**Ideal answer:** Detect with isna().sum(); decide: drop (dropna), fill (fillna with median/mode/constant), forward-fill for time series, or flag; document the choice and check the impact.

**Simple explanation:** Understand why it is missing, then choose.

**Practical example:** Fill missing satisfaction with the median and add a flag.

```python
m=pd.read_csv(D+'messy_sales.csv'); print(m.isna().sum()[lambda s: s>0].to_dict())
```
Result (executed):
```text
{'quantity': 46, 'discount_pct': 30}
```

**Follow-up questions:**
- When is dropping bad?
- How to impute by group?

**Common mistakes:** Filling with 0 blindly.

## Python Q4. loc vs iloc?
**Difficulty:** Medium

**Ideal answer:** loc selects by label or boolean mask; iloc by integer position; both accept row and column selectors.

**Simple explanation:** Names vs numbers.

**Practical example:** df.loc[df.region == 'North', ['order_id','revenue']]

```python
p=pd.read_csv(D+'products.csv'); print(p.loc[p.unit_price>40000,'product_name'].tolist()[:2], p.iloc[0,1])
```
Result (executed):
```text
['Pulsar Smart Watch 007', 'Zenix Headphones 022'] Pulsar Feature Phone 001
```

**Follow-up questions:**
- What is chained assignment?
- Slicing end inclusivity?

**Common mistakes:** Mixing positions and labels.

## Python Q5. Explain groupby with an example.
**Difficulty:** Medium

**Ideal answer:** Split rows into groups, apply an aggregation, combine: df.groupby('region').agg(revenue=('revenue','sum'), orders=('order_id','nunique')).

**Simple explanation:** Split-apply-combine like SQL GROUP BY.

**Practical example:** Revenue by region and category.

```python
s=pd.read_csv(D+'sales_flat.csv'); print(s.groupby('region').revenue.sum().round(0).to_dict())
```
Result (executed):
```text
{'Central': 3720832.0, 'East': 5110208.0, 'North': 12555351.0, 'South': 16582904.0, 'West': 13615004.0}
```

**Follow-up questions:**
- transform vs agg?
- How do you reset the index?

**Common mistakes:** Forgetting reset_index.

## Python Q6. merge vs join vs concat?
**Difficulty:** Medium

**Ideal answer:** merge combines on columns like SQL joins (inner/left/right/outer); join merges on index; concat stacks along an axis.

**Simple explanation:** Merge = SQL join; concat = stack.

**Practical example:** orders.merge(customers, on='customer_id', how='left')

```python
o=pd.read_csv(D+'orders.csv'); c=pd.read_csv(D+'customers.csv'); print(len(o), len(o.merge(c, on='customer_id', how='left')))
```
Result (executed):
```text
12000 12000
```

**Follow-up questions:**
- How do you detect row explosion?
- validate argument?

**Common mistakes:** Duplicate keys causing more rows.

## Python Q7. How do you detect and treat outliers?
**Difficulty:** Medium

**Ideal answer:** Visualise (box/hist), use IQR fences or z-scores, check domain rules, investigate cause; options: keep, cap (winsorise), transform (log), remove with documentation; report with and without.

**Simple explanation:** Find unusual values and decide with reasons.

**Practical example:** Revenue lines above Q3+1.5 IQR.

```python
s=pd.read_csv(D+'sales_flat.csv'); q1,q3=s.revenue.quantile([.25,.75]); print(int((s.revenue>q3+1.5*(q3-q1)).sum()))
```
Result (executed):
```text
2036
```

**Follow-up questions:**
- IQR vs z-score?
- Why not auto-delete?

**Common mistakes:** Deleting valid extreme sales.

## Python Q8. What is a DataFrame?
**Difficulty:** Easy

**Ideal answer:** A 2-D labelled table of columns (Series) with an index, the central pandas structure, similar to a sheet or SQL table.

**Simple explanation:** A table in Python.

**Practical example:** pd.read_csv returns one.

**Follow-up questions:**
- What is a Series?
- dtypes?

**Common mistakes:** Confusing with numpy arrays.

## Python Q9. apply vs map vs vectorised operations?
**Difficulty:** Medium

**Ideal answer:** Vectorised operations on whole columns are fastest; map transforms a Series by a dict/function; apply runs a function row/column-wise (slower). Prefer vectorised/np.where.

**Simple explanation:** Use built-in column maths first.

**Practical example:** np.where(df.revenue > 1000, 'High', 'Low')

```python
s=pd.read_csv(D+'sales_flat.csv'); print(np.where(s.revenue.head(3)>1000,'High','Low').tolist())
```
Result (executed):
```text
['High', 'Low', 'High']
```

**Follow-up questions:**
- When is apply needed?
- What is broadcasting?

**Common mistakes:** Using apply for simple arithmetic.

## Python Q10. How do you read data from CSV, Excel, JSON and an API?
**Difficulty:** Medium

**Ideal answer:** read_csv, read_excel(sheet_name), read_json / json.loads; for APIs requests.get(url, timeout=10).raise_for_status().json() then pd.DataFrame(data).

**Simple explanation:** Different readers, same DataFrame.

**Practical example:** Pull exchange rates from a REST API.

**Follow-up questions:**
- How do you paginate?
- Where do you store API keys?

**Common mistakes:** No timeout or error handling.

## Python Q11. How would you do EDA on a new dataset?
**Difficulty:** Hard

**Ideal answer:** Shape and dtypes; missing and duplicates; summary stats; distributions; categorical frequencies; groupby by key segments; time trends; correlations; outliers; write insight statements and next steps.

**Simple explanation:** A checklist from structure to insight.

**Practical example:** The churn EDA notebook.

**Follow-up questions:**
- What charts do you use?
- How do you avoid false insights?

**Common mistakes:** Plotting everything without a question.

## Python Q12. What is the difference between a shallow and a deep copy?
**Difficulty:** Medium

**Ideal answer:** A shallow copy duplicates the container but shares inner objects; a deep copy duplicates everything. In pandas use df.copy() to avoid SettingWithCopy surprises.

**Simple explanation:** Whether nested objects are shared.

**Practical example:** df2 = df[df.x>0].copy()

**Follow-up questions:**
- What is SettingWithCopyWarning?
- Mutable default args?

**Common mistakes:** Modifying a slice expecting the original to change.

## Python Q13. Write a function to compute the median without using the median function.
**Difficulty:** Hard

**Ideal answer:** Sort the list; if odd length return the middle; if even average the two middle values.

**Simple explanation:** Sort then take the middle.

**Practical example:** def median(l): s=sorted(l); n=len(s); m=n//2; return s[m] if n%2 else (s[m-1]+s[m])/2

```python
def median(l):
    s=sorted(l); n=len(s); m=n//2
    return s[m] if n%2 else (s[m-1]+s[m])/2
print(median([7,3,9,5,100,4]))
```
Result (executed):
```text
6.0
```

**Follow-up questions:**
- Complexity?
- How would you do it for streaming data?

**Common mistakes:** Forgetting the even case.

## Python Q14. How do you speed up slow pandas code?
**Difficulty:** Medium

**Ideal answer:** Vectorise instead of loops/apply; use appropriate dtypes (category); read only needed columns; filter early; use groupby/merge instead of Python loops; chunk big files; consider SQL for heavy aggregation.

**Simple explanation:** Do bulk operations, not row by row.

**Practical example:** np.where instead of apply.

**Follow-up questions:**
- What is chunksize?
- When use Polars/DuckDB?

**Common mistakes:** Iterating rows with iterrows.
