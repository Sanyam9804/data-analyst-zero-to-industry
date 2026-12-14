# Python Answer Key

Every solution was executed; the printed result is what you should get.


## Basics

**1. Store price=1499 and qty=3; print the total.**
```python
price,qty=1499,3; print(price*qty)
```
Output:
```text
4497
```

**2. Print the type of 7/2 and 7//2.**
```python
print(type(7/2).__name__, type(7//2).__name__)
```
Output:
```text
float int
```

**3. Compute 17 mod 5 and 2 to the power 10.**
```python
print(17%5, 2**10)
```
Output:
```text
2 1024
```

**4. Convert the string '1,299.50' to a float.**
```python
print(float('1,299.50'.replace(',','')))
```
Output:
```text
1299.5
```


## Strings

**5. Clean '  mUMbai  ' to 'Mumbai'.**
```python
print('  mUMbai  '.strip().title())
```
Output:
```text
Mumbai
```

**6. Extract the domain from 'aarav.sharma@mail.example'.**
```python
print('aarav.sharma@mail.example'.split('@')[1])
```
Output:
```text
mail.example
```

**7. Count the letter 'a' in 'banana' and replace it with '*'.**
```python
t='banana'; print(t.count('a'), t.replace('a','*'))
```
Output:
```text
3 b*n*n*
```

**8. Format 1234567.891 as '1,234,567.89'.**
```python
print(f'{1234567.891:,.2f}')
```
Output:
```text
1,234,567.89
```

**9. Reverse the string 'analytics'.**
```python
print('analytics'[::-1])
```
Output:
```text
scitylana
```

**10. Is 'Data' in 'Data Analyst'? Print True/False; print the first 4 characters.**
```python
t='Data Analyst'; print('Data' in t, t[:4])
```
Output:
```text
True Data
```


## Lists

**11. Given nums=[4,8,15,16,23,42], print sum, mean and max.**
```python
n=[4,8,15,16,23,42]; print(sum(n), sum(n)/len(n), max(n))
```
Output:
```text
108 18.0 42
```

**12. Sort ['pune','Delhi','mumbai','Agra'] ignoring case.**
```python
print(sorted(['pune','Delhi','mumbai','Agra'], key=str.lower))
```
Output:
```text
['Agra', 'Delhi', 'mumbai', 'pune']
```

**13. Remove duplicates from [3,1,3,2,1] but keep first-appearance order.**
```python
print(list(dict.fromkeys([3,1,3,2,1])))
```
Output:
```text
[3, 1, 2]
```

**14. Print the last two items and every second item of list(range(10)).**
```python
l=list(range(10)); print(l[-2:], l[::2])
```
Output:
```text
[8, 9] [0, 2, 4, 6, 8]
```

**15. Flatten [[1,2],[3],[4,5]] with a comprehension.**
```python
print([v for sub in [[1,2],[3],[4,5]] for v in sub])
```
Output:
```text
[1, 2, 3, 4, 5]
```


## Dicts

**16. Count word frequencies in 'a b a c b a'.**
```python
from collections import Counter; print(dict(Counter('a b a c b a'.split())))
```
Output:
```text
{'a': 3, 'b': 2, 'c': 1}
```

**17. Invert {'a':1,'b':2} to {1:'a',2:'b'}.**
```python
print({v:k for k,v in {'a':1,'b':2}.items()})
```
Output:
```text
{1: 'a', 2: 'b'}
```

**18. Sort {'x':5,'y':9,'z':1} by value descending and print the keys.**
```python
d={'x':5,'y':9,'z':1}; print(sorted(d, key=d.get, reverse=True))
```
Output:
```text
['y', 'x', 'z']
```


## Sets

**19. Common and different cities: A={'Pune','Delhi','Agra'}, B={'Delhi','Goa'}.**
```python
A={'Pune','Delhi','Agra'}; B={'Delhi','Goa'}; print(sorted(A&B), sorted(A-B), sorted(A|B))
```
Output:
```text
['Delhi'] ['Agra', 'Pune'] ['Agra', 'Delhi', 'Goa', 'Pune']
```


## Tuples

**20. Unpack (10, 20, 30) into a, b, c and print b.**
```python
a,b,c=(10,20,30); print(b)
```
Output:
```text
20
```


## Control

**21. Print FizzBuzz results for 1..15 as one list.**
```python
print(['FizzBuzz' if i%15==0 else 'Fizz' if i%3==0 else 'Buzz' if i%5==0 else i for i in range(1,16)])
```
Output:
```text
[1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
```

**22. Label temperatures [12, 25, 33] as Cold (<15), Warm (<30) or Hot.**
```python
print(['Cold' if t<15 else 'Warm' if t<30 else 'Hot' for t in [12,25,33]])
```
Output:
```text
['Cold', 'Warm', 'Hot']
```

**23. Sum the even numbers from 1 to 100.**
```python
print(sum(i for i in range(1,101) if i%2==0))
```
Output:
```text
2550
```

**24. Find the first number >100 divisible by 7 using a while loop.**
```python
n=101
while n%7: n+=1
print(n)
```
Output:
```text
105
```

**25. Use enumerate to print position and city for ['A','B','C'] as one list of tuples.**
```python
print(list(enumerate(['A','B','C'],1)))
```
Output:
```text
[(1, 'A'), (2, 'B'), (3, 'C')]
```


## Functions

**26. Write is_even(n); test on 4 and 7.**
```python
def is_even(n): return n%2==0
print(is_even(4), is_even(7))
```
Output:
```text
True False
```

**27. Write aov(revenue, orders) returning None when orders is 0; test (1000,4) and (500,0).**
```python
def aov(r,o): return r/o if o else None
print(aov(1000,4), aov(500,0))
```
Output:
```text
250.0 None
```

**28. Write a function that returns min, max and mean of a list as a tuple.**
```python
def stats3(l): return min(l), max(l), sum(l)/len(l)
print(stats3([2,4,9]))
```
Output:
```text
(2, 9, 5.0)
```

**29. Write cagr(start, end, years) and test (100, 144, 2).**
```python
def cagr(a,b,y): return (b/a)**(1/y)-1
print(round(cagr(100,144,2),4))
```
Output:
```text
0.2
```

**30. Use a lambda with sorted to order [('a',3),('b',1),('c',2)] by the number.**
```python
print(sorted([('a',3),('b',1),('c',2)], key=lambda t:t[1]))
```
Output:
```text
[('b', 1), ('c', 2), ('a', 3)]
```

**31. Use map to square [1,2,3].**
```python
print(list(map(lambda v:v*v,[1,2,3])))
```
Output:
```text
[1, 4, 9]
```

**32. Write a function that returns the n-th Fibonacci number; print the 10th.**
```python
def fib(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a
print(fib(10))
```
Output:
```text
55
```


## Errors

**33. Write safe_div(a,b) using try/except ZeroDivisionError returning None.**
```python
def safe_div(a,b):
    try: return a/b
    except ZeroDivisionError: return None
print(safe_div(4,2), safe_div(1,0))
```
Output:
```text
2.0 None
```

**34. Convert ['10','x','30'] to ints, skipping invalid values.**
```python
out=[]
for t in ['10','x','30']:
    try: out.append(int(t))
    except ValueError: pass
print(out)
```
Output:
```text
[10, 30]
```


## OOP

**35. Create class Order(amount,status) with is_valid() (status != 'Cancelled'); test it.**
```python
class Order:
    def __init__(self,a,s): self.amount=a; self.status=s
    def is_valid(self): return self.status!='Cancelled'
print(Order(10,'Delivered').is_valid(), Order(5,'Cancelled').is_valid())
```
Output:
```text
True False
```


## NumPy

**36. Create np.arange(1,11) and print its mean and std (population).**
```python
import numpy as np; a=np.arange(1,11); print(a.mean(), round(a.std(),4))
```
Output:
```text
5.5 2.8723
```

**37. Reshape 1..12 into 3x4 and print column sums.**
```python
import numpy as np; print(np.arange(1,13).reshape(3,4).sum(axis=0))
```
Output:
```text
[15 18 21 24]
```

**38. Use boolean masking to select values >5 from [3,8,1,9,6].**
```python
import numpy as np; a=np.array([3,8,1,9,6]); print(a[a>5])
```
Output:
```text
[8 9 6]
```

**39. Use np.where to label scores [40,75,90] as Pass (>=50) or Fail.**
```python
import numpy as np; print(np.where(np.array([40,75,90])>=50,'Pass','Fail'))
```
Output:
```text
['Fail' 'Pass' 'Pass']
```

**40. Standardise [10,20,30,40] to z-scores (population std).**
```python
import numpy as np; a=np.array([10,20,30,40]); print(((a-a.mean())/a.std()).round(3))
```
Output:
```text
[-1.342 -0.447  0.447  1.342]
```

**41. Compute the 25th, 50th, 75th percentiles of [1,2,3,4,5,6,7,8,9,10].**
```python
import numpy as np; print(np.percentile(range(1,11),[25,50,75]))
```
Output:
```text
[3.25 5.5  7.75]
```

**42. Cumulative sum of [5,10,15,20].**
```python
import numpy as np; print(np.cumsum([5,10,15,20]))
```
Output:
```text
[ 5 15 30 50]
```

**43. Broadcast: add [10,20,30] to every row of a 2x3 array of ones.**
```python
import numpy as np; print(np.ones((2,3))+np.array([10,20,30]))
```
Output:
```text
[[11. 21. 31.]
 [11. 21. 31.]]
```

**44. Simulate 1000 coin flips with seed 1; print the number of heads.**
```python
import numpy as np; r=np.random.default_rng(1); print(int(r.integers(0,2,1000).sum()))
```
Output:
```text
491
```

**45. Correlation coefficient of x=[1,2,3,4,5], y=[2,4,5,4,5].**
```python
import numpy as np; print(round(np.corrcoef([1,2,3,4,5],[2,4,5,4,5])[0,1],4))
```
Output:
```text
0.7746
```


## Pandas

**46. Load sales_flat.csv: print rows and columns.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.shape)
```
Output:
```text
(20990, 18)
```

**47. Print the data types of the first 5 columns of sales_flat.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.dtypes.head(5).astype(str).to_dict())
```
Output:
```text
{'order_id': 'int64', 'order_date': 'datetime64[us]', 'customer_id': 'int64', 'region': 'str', 'state': 'str'}
```

**48. How many unique customers are in sales_flat?**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.customer_id.nunique())
```
Output:
```text
1455
```

**49. Total revenue and total profit.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(round(s.revenue.sum(),2), round(s.profit.sum(),2))
```
Output:
```text
51584298.55 12008575.97
```

**50. Number of lines per region (sorted high to low).**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.region.value_counts().to_dict())
```
Output:
```text
{'South': 6714, 'West': 5461, 'North': 5151, 'East': 2071, 'Central': 1593}
```

**51. Revenue of Electronics in the North region.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(round(s[(s.category=='Electronics')&(s.region=='North')].revenue.sum(),2))
```
Output:
```text
7067650.85
```

**52. Top 3 products by revenue.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.groupby('product_name').revenue.sum().nlargest(3).round(0).to_dict())
```
Output:
```text
{'Zenix Headphones 022': 2221844.0, 'Pulsar Smart Watch 007': 2040607.0, 'Zenix Wireless Earbuds 026': 1935288.0}
```

**53. Lines with discount_pct >= 15: count.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print((s.discount_pct>=15).sum())
```
Output:
```text
5103
```

**54. Add a column margin_pct = profit/revenue*100; print its mean.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
s['margin_pct']=s.profit/s.revenue*100; print(round(s.margin_pct.mean(),2))
```
Output:
```text
31.36
```

**55. Number of loss-making lines (profit < 0).**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print((s.profit<0).sum())
```
Output:
```text
528
```

**56. Customers in customers.csv by segment.**
```python
c=pd.read_csv(D+'customers.csv')
print(c.segment.value_counts().to_dict())
```
Output:
```text
{'Regular': 1077, 'Budget': 488, 'Premium': 435}
```

**57. Customers with missing email.**
```python
c=pd.read_csv(D+'customers.csv')
print(c.email.isna().sum())
```
Output:
```text
132
```

**58. Average salary by department_id.**
```python
e=pd.read_csv(D+'employees.csv',parse_dates=['hire_date'])
print(e.groupby('department_id').salary.mean().round(0).to_dict())
```
Output:
```text
{1: 42325.0, 2: 47533.0, 3: 91729.0, 4: 46929.0, 5: 63159.0, 6: 50510.0, 7: 34238.0, 8: 81536.0}
```

**59. Number of employees hired in 2022.**
```python
e=pd.read_csv(D+'employees.csv',parse_dates=['hire_date'])
print((e.hire_date.dt.year==2022).sum())
```
Output:
```text
28
```

**60. Highest paid employee (first_name, salary).**
```python
e=pd.read_csv(D+'employees.csv',parse_dates=['hire_date'])
r=e.loc[e.salary.idxmax()]; print(r.first_name, r.salary)
```
Output:
```text
Varun 186000
```

**61. Sort products by price desc; print the top 3 product names.**
```python
p=pd.read_csv(D+'products.csv'); print(p.sort_values('unit_price',ascending=False).product_name.head(3).tolist())
```
Output:
```text
['Zenix Headphones 022', 'Pulsar Smart Watch 007', 'Voltix Headphones 006']
```

**62. Using iloc print rows 2-3 and columns 0-2 of products.**
```python
p=pd.read_csv(D+'products.csv'); print(p.iloc[2:4,0:3].to_dict('records'))
```
Output:
```text
[{'product_id': 3, 'product_name': 'Voltix Fitness Band 003', 'category': 'Electronics'}, {'product_id': 4, 'product_name': 'Zenix Charger 004', 'category': 'Electronics'}]
```

**63. Using loc print product_name and unit_price where unit_price>40000.**
```python
p=pd.read_csv(D+'products.csv'); print(p.loc[p.unit_price>40000,['product_name','unit_price']].to_dict('records'))
```
Output:
```text
[{'product_name': 'Pulsar Smart Watch 007', 'unit_price': 40209.0}, {'product_name': 'Zenix Headphones 022', 'unit_price': 43059.0}]
```

**64. describe() of unit_price (count, mean, 50%).**
```python
p=pd.read_csv(D+'products.csv'); d=p.unit_price.describe(); print(int(d['count']), round(d['mean'],1), d['50%'])
```
Output:
```text
120 4218.4 1649.0
```

**65. How many products are inactive?**
```python
p=pd.read_csv(D+'products.csv'); print((~p.is_active).sum())
```
Output:
```text
7
```


## Cleaning

**66. messy_sales: how many exact duplicate rows?**
```python
m=pd.read_csv(D+'messy_sales.csv'); print(m.duplicated().sum())
```
Output:
```text
55
```

**67. messy_sales: missing values per column (non-zero only).**
```python
m=pd.read_csv(D+'messy_sales.csv'); n=m.isna().sum(); print(n[n>0].to_dict())
```
Output:
```text
{'quantity': 46, 'discount_pct': 30}
```

**68. messy_sales: unique region spellings before and after strip+title.**
```python
m=pd.read_csv(D+'messy_sales.csv'); print(m.region.nunique(), m.region.str.strip().str.title().nunique())
```
Output:
```text
15 5
```

**69. messy_sales: convert unit_price text like 'Rs. 1,299' to numbers; how many were text?**
```python
m=pd.read_csv(D+'messy_sales.csv'); n=pd.to_numeric(m.unit_price,errors='coerce'); print(n.isna().sum())
```
Output:
```text
40
```

**70. messy_sales: count 'N/A' in discount_pct.**
```python
m=pd.read_csv(D+'messy_sales.csv'); print((m.discount_pct=='N/A').sum())
```
Output:
```text
0
```

**71. messy_sales: rows with quantity <= 0.**
```python
m=pd.read_csv(D+'messy_sales.csv'); print((m.quantity<=0).sum())
```
Output:
```text
3
```

**72. messy_sales: rows with quantity > 50 (outliers).**
```python
m=pd.read_csv(D+'messy_sales.csv'); print((m.quantity>50).sum())
```
Output:
```text
3
```

**73. messy_sales: how many order_date values are in ISO format YYYY-MM-DD?**
```python
m=pd.read_csv(D+'messy_sales.csv'); print(m.order_date.str.match(r'^\d{4}-\d{2}-\d{2}$').sum())
```
Output:
```text
1398
```

**74. messy_sales: parse all dates (3 formats) into one datetime column; count failures.**
```python
m=pd.read_csv(D+'messy_sales.csv'); d1=pd.to_datetime(m.order_date,format='%Y-%m-%d',errors='coerce'); d2=pd.to_datetime(m.order_date,format='%d/%m/%Y',errors='coerce'); d3=pd.to_datetime(m.order_date,format='%b %d, %Y',errors='coerce'); d=d1.fillna(d2).fillna(d3); print(d.isna().sum())
```
Output:
```text
0
```

**75. messy_customers: count invalid emails (no @), ignoring blanks.**
```python
m=pd.read_csv(D+'messy_customers.csv'); e=m.email.dropna(); print((~e.str.contains('@')).sum())
```
Output:
```text
65
```

**76. messy_customers: standardise gender to Male/Female/Unknown; counts.**
```python
m=pd.read_csv(D+'messy_customers.csv'); g=m.gender.str.strip().str.lower().map({'m':'Male','male':'Male','f':'Female','female':'Female'}).fillna('Unknown'); print(g.value_counts().to_dict())
```
Output:
```text
{'Female': 463, 'Male': 448, 'Unknown': 19}
```

**77. messy_customers: duplicates by customer_id (case-insensitive names).**
```python
m=pd.read_csv(D+'messy_customers.csv'); print(m.duplicated('customer_id').sum())
```
Output:
```text
30
```

**78. messy_hr: convert 'INR 45,000' monthly_income to numbers; count converted from text.**
```python
m=pd.read_csv(D+'messy_hr.csv'); t=m.monthly_income.astype(str).str.contains('INR'); print(t.sum())
```
Output:
```text
50
```

**79. messy_hr: count impossible ages (<18 or >70).**
```python
m=pd.read_csv(D+'messy_hr.csv'); print(((m.age<18)|(m.age>70)).sum())
```
Output:
```text
40
```

**80. messy_hr: fill missing job_satisfaction with the median; print the median.**
```python
m=pd.read_csv(D+'messy_hr.csv'); print(m.job_satisfaction.median(), m.job_satisfaction.isna().sum())
```
Output:
```text
3.0 55
```


## GroupBy

**81. Revenue by year.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.groupby(s.order_date.dt.year).revenue.sum().round(0).to_dict())
```
Output:
```text
{2023: 13873157.0, 2024: 16955676.0, 2025: 20755466.0}
```

**82. Orders and revenue by channel.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.groupby('channel').agg(orders=('order_id','nunique'),rev=('revenue','sum')).round(0).to_dict('index'))
```
Output:
```text
{'Marketplace': {'orders': 2289, 'rev': 10509939.0}, 'Mobile App': {'orders': 3945, 'rev': 17881372.0}, 'Store': {'orders': 1774, 'rev': 7668583.0}, 'Website': {'orders': 3393, 'rev': 15524404.0}}
```

**83. Average discount by category.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print(s.groupby('category').discount_pct.mean().round(2).to_dict())
```
Output:
```text
{'Beauty': 7.13, 'Books & Stationery': 7.06, 'Electronics': 7.02, 'Fashion': 7.1, 'Home & Kitchen': 7.15, 'Sports': 6.91}
```

**84. Category with the highest profit margin %.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
g=s.groupby('category')[['profit','revenue']].sum(); print((g.profit/g.revenue).idxmax())
```
Output:
```text
Beauty
```

**85. Monthly revenue 2025: best month name.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
m=s[s.order_date.dt.year==2025].groupby(s.order_date.dt.month).revenue.sum(); print(m.idxmax(), round(m.max(),0))
```
Output:
```text
11 2286992.0
```

**86. Region x year pivot of revenue (2025 column).**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
p=s.pivot_table(index='region',columns=s.order_date.dt.year,values='revenue',aggfunc='sum'); print(p[2025].round(0).to_dict())
```
Output:
```text
{'Central': 1326522.0, 'East': 1869917.0, 'North': 4998094.0, 'South': 6793494.0, 'West': 5767438.0}
```

**87. Share of revenue by category (%), rounded to 1 decimal.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
print((100*s.groupby('category').revenue.sum()/s.revenue.sum()).round(1).to_dict())
```
Output:
```text
{'Beauty': 4.8, 'Books & Stationery': 2.4, 'Electronics': 55.9, 'Fashion': 15.3, 'Home & Kitchen': 16.6, 'Sports': 4.9}
```


## Merge

**88. Merge orders with customers; count orders per region.**
```python
o=pd.read_csv(D+'orders.csv'); c=pd.read_csv(D+'customers.csv'); print(o.merge(c,on='customer_id',how='left').region.value_counts().to_dict())
```
Output:
```text
{'South': 3825, 'West': 3114, 'North': 2957, 'East': 1191, 'Central': 913}
```

**89. Merge sales lines with products; revenue (qty*price) per category.**
```python
s=pd.read_csv(D+'sales.csv'); p=pd.read_csv(D+'products.csv'); m=s.merge(p[['product_id','category']],on='product_id'); m['r']=m.quantity*m.unit_price_x if 'unit_price_x' in m else m.quantity*m.unit_price; print(m.groupby('category').r.sum().round(0).to_dict())
```
Output:
```text
{'Beauty': 2738792.0, 'Books & Stationery': 1440519.0, 'Electronics': 32400467.0, 'Fashion': 8937336.0, 'Home & Kitchen': 9756800.0, 'Sports': 2851015.0}
```

**90. Customers who never ordered (left merge indicator).**
```python
o=pd.read_csv(D+'orders.csv'); c=pd.read_csv(D+'customers.csv'); m=c.merge(o[['customer_id']].drop_duplicates(),on='customer_id',how='left',indicator=True); print((m._merge=='left_only').sum())
```
Output:
```text
524
```

**91. Concatenate two halves of products and confirm 120 rows.**
```python
p=pd.read_csv(D+'products.csv'); print(len(pd.concat([p.iloc[:60],p.iloc[60:]])))
```
Output:
```text
120
```


## Time

**92. Resample daily orders to weekly counts; print the number of weeks.**
```python
o=pd.read_csv(D+'orders.csv',parse_dates=['order_date']); print(len(o.resample('W',on='order_date').size()))
```
Output:
```text
158
```

**93. Day of week with the most orders.**
```python
o=pd.read_csv(D+'orders.csv',parse_dates=['order_date']); print(o.order_date.dt.day_name().value_counts().idxmax())
```
Output:
```text
Tuesday
```

**94. Days between order and shipping: mean (non-cancelled).**
```python
o=pd.read_csv(D+'orders.csv',parse_dates=['order_date','ship_date']); print(round((o.ship_date-o.order_date).dt.days.mean(),2))
```
Output:
```text
4.01
```

**95. Rolling 3-month average of monthly revenue: last value.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
m=s.resample('MS',on='order_date').revenue.sum(); print(round(m.rolling(3).mean().iloc[-1],0))
```
Output:
```text
2149650.0
```


## Analytics

**96. Churn rate by contract type.**
```python
ch=pd.read_csv(D+'churn.csv')
print(ch.groupby('contract').churned.apply(lambda s:(s=='Yes').mean()).round(3).to_dict())
```
Output:
```text
{'Month-to-month': 0.478, 'One year': 0.143, 'Two year': 0.04}
```

**97. Attrition rate by overtime.**
```python
h=pd.read_csv(D+'hr_attrition.csv')
print(h.groupby('overtime').attrition.apply(lambda s:(s=='Yes').mean()).round(3).to_dict())
```
Output:
```text
{'No': 0.151, 'Yes': 0.318}
```

**98. Correlation matrix: income, tenure, age (round 2).**
```python
h=pd.read_csv(D+'hr_attrition.csv')
print(h[['monthly_income','years_at_company','age']].corr().round(2).values.tolist())
```
Output:
```text
[[1.0, 0.53, 0.3], [0.53, 1.0, 0.56], [0.3, 0.56, 1.0]]
```

**99. RFM: customer with the highest revenue and their order count.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
g=s.groupby('customer_id').agg(rev=('revenue','sum'),n=('order_id','nunique')); r=g.rev.idxmax(); print(r, round(g.rev.max(),0), g.loc[r,'n'])
```
Output:
```text
1586 653199.0 119
```

**100. Repeat customer rate (customers with 2+ orders / all buyers).**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
n=s.groupby('customer_id').order_id.nunique(); print(round((n>=2).mean(),4))
```
Output:
```text
0.7849
```

**101. Pareto: share of revenue from the top 20% customers.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
r=s.groupby('customer_id').revenue.sum().sort_values(ascending=False); k=int(len(r)*.2); print(round(r.head(k).sum()/r.sum(),4))
```
Output:
```text
0.6475
```

**102. Marketing ROAS by channel.**
```python
m=pd.read_csv(D+'marketing_campaigns.csv'); g=m.groupby('channel')[['revenue','spend']].sum(); print((g.revenue/g.spend).round(2).to_dict())
```
Output:
```text
{'Affiliate': 7.01, 'Email': 8.51, 'Facebook/Instagram': 3.62, 'Google Search': 2.98, 'Influencer': 1.4, 'YouTube': 2.85}
```

**103. E-commerce conversion rate by device.**
```python
e=pd.read_csv(D+'ecommerce_sessions.csv'); print(e.groupby('device').purchased.mean().round(4).to_dict())
```
Output:
```text
{'Desktop': 0.1091, 'Mobile': 0.0567, 'Tablet': 0.0706}
```

**104. Funnel: share of sessions at each step.**
```python
e=pd.read_csv(D+'ecommerce_sessions.csv'); print(e[['viewed_product','added_to_cart','started_checkout','purchased']].mean().round(4).to_dict())
```
Output:
```text
{'viewed_product': 0.6926, 'added_to_cart': 0.1702, 'started_checkout': 0.0978, 'purchased': 0.0726}
```

**105. Monthly retention proxy: customers who ordered in both 2024 and 2025.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
a=set(s[s.order_date.dt.year==2024].customer_id); b=set(s[s.order_date.dt.year==2025].customer_id); print(len(a&b), round(len(a&b)/len(a),4))
```
Output:
```text
788 0.8033
```

**106. Linear regression of income on tenure (slope).**
```python
h=pd.read_csv(D+'hr_attrition.csv')
import numpy as np; print(round(np.polyfit(h.years_at_company,h.monthly_income,1)[0],1))
```
Output:
```text
2658.8
```

**107. Outliers in revenue per line using IQR fences: count.**
```python
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date'])
q1,q3=s.revenue.quantile([.25,.75]); print(((s.revenue<q1-1.5*(q3-q1))|(s.revenue>q3+1.5*(q3-q1))).sum())
```
Output:
```text
2036
```

**108. Financial: operating margin by business unit.**
```python
f=pd.read_csv(D+'financial_monthly.csv'); g=f.groupby('business_unit')[['operating_profit','revenue']].sum(); print((g.operating_profit/g.revenue).round(3).to_dict())
```
Output:
```text
{'B2B Sales': 0.083, 'E-commerce': 0.121, 'Marketplace': 0.036, 'Retail Stores': 0.141}
```

**109. Retail: gross margin % by category (all stores).**
```python
r=pd.read_csv(D+'retail_store_daily.csv'); g=r.groupby('category')[['revenue','cogs']].sum(); print(((g.revenue-g.cogs)/g.revenue).round(3).to_dict())
```
Output:
```text
{'Apparel': 0.38, 'Beauty': 0.42, 'Electronics': 0.12, 'Grocery': 0.14, 'Home': 0.3}
```

**110. Inventory: products below reorder level (rows).**
```python
i=pd.read_csv(D+'inventory.csv'); print((i.stock_qty<i.reorder_level).sum())
```
Output:
```text
39
```

**111. Payments: success rate by method.**
```python
p=pd.read_csv(D+'payments.csv'); print(p.groupby('method').status.apply(lambda s:(s=='Success').mean()).round(3).to_dict())
```
Output:
```text
{'COD': 0.926, 'Credit Card': 0.935, 'Debit Card': 0.933, 'Net Banking': 0.916, 'UPI': 0.931, 'Wallet': 0.926}
```
