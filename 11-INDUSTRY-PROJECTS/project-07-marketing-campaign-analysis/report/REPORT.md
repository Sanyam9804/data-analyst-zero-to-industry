# Project 7 Report: Marketing Campaign Analysis

## Executive summary
All numbers below were computed from the project data by code (see notebook).

```text
Total spend Rs. 1916044 | revenue Rs. 8289765 | ROAS 4.33 | CAC Rs. 890.8
                    ROAS      CAC  CVR_%  CTR_%
channel                                        
Email               8.51   487.93   3.81   3.08
Affiliate           7.01   516.91   4.36   1.97
Facebook/Instagram  3.62  1056.86   3.18   1.29
Google Search       2.98  1202.29   5.42   4.87
YouTube             2.85  1388.63   1.98   0.53
Influencer          1.40  2701.01   2.10   0.95
Campaigns below break-even (ROAS<1): 2 of 72
```

## Recommendations
- Shift incremental budget toward the highest-ROAS channels (email, affiliate) but test for saturation before large moves.
- Reduce or fix influencer spend (lowest ROAS and highest CAC) unless brand goals justify it.
- Cut campaigns with ROAS below 1 and re-allocate.
- Measure true incrementality with geo/holdout tests.

## Limitations
ROAS is revenue attributed by the campaign tool; it ignores margin and cross-channel effects. Synthetic data.
