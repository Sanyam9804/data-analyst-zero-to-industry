# Python Exercises (questions only)

Data files: `15-PRACTICE-LAB/datasets/`. In a notebook start with:
```python
import pandas as pd, numpy as np
D = '../../15-PRACTICE-LAB/datasets/'
```
Answers: `../answers/python_answers.md`.


## Basics

1. Store price=1499 and qty=3; print the total.
2. Print the type of 7/2 and 7//2.
3. Compute 17 mod 5 and 2 to the power 10.
4. Convert the string '1,299.50' to a float.

## Strings

5. Clean '  mUMbai  ' to 'Mumbai'.
6. Extract the domain from 'aarav.sharma@mail.example'.
7. Count the letter 'a' in 'banana' and replace it with '*'.
8. Format 1234567.891 as '1,234,567.89'.
9. Reverse the string 'analytics'.
10. Is 'Data' in 'Data Analyst'? Print True/False; print the first 4 characters.

## Lists

11. Given nums=[4,8,15,16,23,42], print sum, mean and max.
12. Sort ['pune','Delhi','mumbai','Agra'] ignoring case.
13. Remove duplicates from [3,1,3,2,1] but keep first-appearance order.
14. Print the last two items and every second item of list(range(10)).
15. Flatten [[1,2],[3],[4,5]] with a comprehension.

## Dicts

16. Count word frequencies in 'a b a c b a'.
17. Invert {'a':1,'b':2} to {1:'a',2:'b'}.
18. Sort {'x':5,'y':9,'z':1} by value descending and print the keys.

## Sets

19. Common and different cities: A={'Pune','Delhi','Agra'}, B={'Delhi','Goa'}.

## Tuples

20. Unpack (10, 20, 30) into a, b, c and print b.

## Control

21. Print FizzBuzz results for 1..15 as one list.
22. Label temperatures [12, 25, 33] as Cold (<15), Warm (<30) or Hot.
23. Sum the even numbers from 1 to 100.
24. Find the first number >100 divisible by 7 using a while loop.
25. Use enumerate to print position and city for ['A','B','C'] as one list of tuples.

## Functions

26. Write is_even(n); test on 4 and 7.
27. Write aov(revenue, orders) returning None when orders is 0; test (1000,4) and (500,0).
28. Write a function that returns min, max and mean of a list as a tuple.
29. Write cagr(start, end, years) and test (100, 144, 2).
30. Use a lambda with sorted to order [('a',3),('b',1),('c',2)] by the number.
31. Use map to square [1,2,3].
32. Write a function that returns the n-th Fibonacci number; print the 10th.

## Errors

33. Write safe_div(a,b) using try/except ZeroDivisionError returning None.
34. Convert ['10','x','30'] to ints, skipping invalid values.

## OOP

35. Create class Order(amount,status) with is_valid() (status != 'Cancelled'); test it.

## NumPy

36. Create np.arange(1,11) and print its mean and std (population).
37. Reshape 1..12 into 3x4 and print column sums.
38. Use boolean masking to select values >5 from [3,8,1,9,6].
39. Use np.where to label scores [40,75,90] as Pass (>=50) or Fail.
40. Standardise [10,20,30,40] to z-scores (population std).
41. Compute the 25th, 50th, 75th percentiles of [1,2,3,4,5,6,7,8,9,10].
42. Cumulative sum of [5,10,15,20].
43. Broadcast: add [10,20,30] to every row of a 2x3 array of ones.
44. Simulate 1000 coin flips with seed 1; print the number of heads.
45. Correlation coefficient of x=[1,2,3,4,5], y=[2,4,5,4,5].

## Pandas

46. Load sales_flat.csv: print rows and columns.
47. Print the data types of the first 5 columns of sales_flat.
48. How many unique customers are in sales_flat?
49. Total revenue and total profit.
50. Number of lines per region (sorted high to low).
51. Revenue of Electronics in the North region.
52. Top 3 products by revenue.
53. Lines with discount_pct >= 15: count.
54. Add a column margin_pct = profit/revenue*100; print its mean.
55. Number of loss-making lines (profit < 0).
56. Customers in customers.csv by segment.
57. Customers with missing email.
58. Average salary by department_id.
59. Number of employees hired in 2022.
60. Highest paid employee (first_name, salary).
61. Sort products by price desc; print the top 3 product names.
62. Using iloc print rows 2-3 and columns 0-2 of products.
63. Using loc print product_name and unit_price where unit_price>40000.
64. describe() of unit_price (count, mean, 50%).
65. How many products are inactive?

## Cleaning

66. messy_sales: how many exact duplicate rows?
67. messy_sales: missing values per column (non-zero only).
68. messy_sales: unique region spellings before and after strip+title.
69. messy_sales: convert unit_price text like 'Rs. 1,299' to numbers; how many were text?
70. messy_sales: count 'N/A' in discount_pct.
71. messy_sales: rows with quantity <= 0.
72. messy_sales: rows with quantity > 50 (outliers).
73. messy_sales: how many order_date values are in ISO format YYYY-MM-DD?
74. messy_sales: parse all dates (3 formats) into one datetime column; count failures.
75. messy_customers: count invalid emails (no @), ignoring blanks.
76. messy_customers: standardise gender to Male/Female/Unknown; counts.
77. messy_customers: duplicates by customer_id (case-insensitive names).
78. messy_hr: convert 'INR 45,000' monthly_income to numbers; count converted from text.
79. messy_hr: count impossible ages (<18 or >70).
80. messy_hr: fill missing job_satisfaction with the median; print the median.

## GroupBy

81. Revenue by year.
82. Orders and revenue by channel.
83. Average discount by category.
84. Category with the highest profit margin %.
85. Monthly revenue 2025: best month name.
86. Region x year pivot of revenue (2025 column).
87. Share of revenue by category (%), rounded to 1 decimal.

## Merge

88. Merge orders with customers; count orders per region.
89. Merge sales lines with products; revenue (qty*price) per category.
90. Customers who never ordered (left merge indicator).
91. Concatenate two halves of products and confirm 120 rows.

## Time

92. Resample daily orders to weekly counts; print the number of weeks.
93. Day of week with the most orders.
94. Days between order and shipping: mean (non-cancelled).
95. Rolling 3-month average of monthly revenue: last value.

## Analytics

96. Churn rate by contract type.
97. Attrition rate by overtime.
98. Correlation matrix: income, tenure, age (round 2).
99. RFM: customer with the highest revenue and their order count.
100. Repeat customer rate (customers with 2+ orders / all buyers).
101. Pareto: share of revenue from the top 20% customers.
102. Marketing ROAS by channel.
103. E-commerce conversion rate by device.
104. Funnel: share of sessions at each step.
105. Monthly retention proxy: customers who ordered in both 2024 and 2025.
106. Linear regression of income on tenure (slope).
107. Outliers in revenue per line using IQR fences: count.
108. Financial: operating margin by business unit.
109. Retail: gross margin % by category (all stores).
110. Inventory: products below reorder level (rows).
111. Payments: success rate by method.
