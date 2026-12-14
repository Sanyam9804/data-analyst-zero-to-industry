# Lesson 4: Forecasting and Time-Series Fundamentals

> Module: 09-ADVANCED-ANALYTICS | Lesson file: `04-forecasting-and-time-series.md`

## 1. Topic introduction
Estimate future values from history with simple, explainable methods.

## 2. Learning objectives
By the end of this lesson you will be able to:
- Identify trend, seasonality and noise
- Build naive, seasonal naive, moving-average and trend forecasts
- Measure error with MAE/MAPE
- Use Holt-Winters as a next step

## 3. Prerequisites
Python lessons (pandas) and SQL basics.

## 4. Concept explanation
**Components:** trend, seasonality (repeating), noise. **Baselines first:** naive (last value), seasonal naive (same month last year), moving average, linear trend. **Backtest:** hold out the last 6-12 periods, forecast them, compare errors: MAE = mean |actual - forecast|; MAPE = mean |error|/actual.
**Holt-Winters (exponential smoothing)** captures trend + seasonality: `ExponentialSmoothing(y, trend='add', seasonal='mul', seasonal_periods=12)`.
**Rules:** beat the baseline or do not use the fancier model; show prediction ranges; revisit regularly; explain assumptions (no price change, no new competitor).

## 5. Why it is important
Planning, inventory and budgeting need forecasts; baseline thinking prevents overfitting.

## 6. Real-world business example
Forecast Q1 2026 revenue to set stock levels.

## 7. Syntax or formula
MAPE = mean(|actual - forecast| / actual)

## 8. Step-by-step demonstration
**The code**

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])
y = s.resample('MS', on='order_date').revenue.sum()
train, test = y[:-6], y[-6:]
naive = pd.Series(train.iloc[-1], index=test.index)
snaive = pd.Series(train.iloc[-12:-6].values, index=test.index) * (train.iloc[-6:].sum() / train.iloc[-18:-12].sum())
hw = ExponentialSmoothing(train, trend='add', seasonal='mul', seasonal_periods=12).fit().forecast(6)
mape = lambda f: round((abs(test - f) / test).mean() * 100, 1)
print({'naive': mape(naive), 'seasonal naive': mape(snaive), 'holt-winters': mape(hw)})
```

**Line by line**

| Line | What it does |
|---|---|
| `from statsmodels.tsa.holtwinters import ExponentialSmoothing` | Import. |
| `s = pd.read_csv(D + 'sales_flat.csv', parse_dates=['order_date'])` | Data. |
| `y = s.resample('MS', on='order_date').revenue.sum()` | Monthly revenue (36 points). |
| `train, test = y[:-6], y[-6:]` | Hold out the last 6 months. |
| `naive = pd.Series(train.iloc[-1], index=test.index)` | Naive baseline. |
| `snaive = pd.Series(train.iloc[-12:-6].values, index=test.index) * (train.iloc[-6:].sum() / train.iloc[-18:-12].sum())` | Seasonal naive scaled by growth. |
| `hw = ExponentialSmoothing(train, trend='add', seasonal='mul', seasonal_periods=12).fit().forecast(6)` | Holt-Winters. |
| `mape = lambda f: round((abs(test - f) / test).mean() * 100, 1)` | MAPE function. |
| `print({'naive': mape(naive), 'seasonal naive': mape(snaive), 'holt-winters': mape(hw)})` | Compare methods (% error). |

## 9. Practical exercise
Forecast the next 3 months (2026-01 to 2026-03) with Holt-Winters trained on all 36 months and print them (Rs. million).

## 10. Expected output
Demo output (produced by actually running the code on the practice data):

```text
{'naive': np.float64(15.3), 'seasonal naive': np.float64(21.1), 'holt-winters': np.float64(5.2)}
```

**Practical exercise - what your answer should produce:**

```text
{Timestamp('2026-01-01 00:00:00'): 1.56, Timestamp('2026-02-01 00:00:00'): 1.51, Timestamp('2026-03-01 00:00:00'): 1.65}
```

## 11. Common mistakes
- Forecasting without a baseline.
- No holdout test.
- Ignoring special events.

## 12. Best practices
- Report ranges.
- Re-forecast monthly.

## 13. Beginner questions
1. What is seasonality?

## 14. Intermediate questions
1. What is MAPE?

## 15. Advanced questions
1. When is a simple forecast better than a complex one?

## 16. Interview questions
1. How do you evaluate a forecast?

## 17. Detailed solutions
**Practical exercise**

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing
s=pd.read_csv(D+'sales_flat.csv',parse_dates=['order_date']); y=s.resample('MS',on='order_date').revenue.sum()
f=ExponentialSmoothing(y,trend='add',seasonal='mul',seasonal_periods=12).fit().forecast(3); print((f/1e6).round(2).to_dict())
```
State the assumption that growth and seasonality continue.

**Beginner questions**

1. Repeating calendar-linked pattern.

**Intermediate questions**

1. Mean absolute percentage error.

**Advanced questions**

1. When data is short/noisy; complex models may overfit and are harder to explain.

**Interview questions**

1. Backtest on a holdout and compare MAE/MAPE to a naive baseline.

## 18. Completion checklist
- [ ] I can identify trend, seasonality and noise
- [ ] I can build naive, seasonal naive, moving-average and trend forecasts
- [ ] I can measure error with MAE/MAPE
- [ ] I can use Holt-Winters as a next step
- [ ] I completed the practical exercise on my own before reading the solution
- [ ] I answered the beginner and intermediate questions
- [ ] I can explain this topic out loud in under one minute

_This topic is marked complete in the tracker only after the practical exercise is done._
