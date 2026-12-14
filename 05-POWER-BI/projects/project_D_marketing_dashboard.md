# Power BI Project D: Marketing Campaign Dashboard (Industry Project 7)

> **Validation status:** Not validated in Power BI Desktop (not available when this repo was built). The data files, M and DAX were written carefully, and every *checksum* value below was computed independently in Python from the same CSVs - if your report shows a different number, you have a model/DAX/filter mistake to find.

## Problem statement
The CMO wants to know which channels deliver return on spend and where to move budget.

## Business requirements
- Spend, revenue, ROAS, ROI, CPC, CAC, CTR, conversion rate
- Channel ranking and campaign table
- Monthly spend vs revenue

## Data (already prepared in `05-POWER-BI/data/`)
`marketing_campaigns.csv` (72 campaigns, 6 channels).

## Data model
Single fact table plus optional date table from start_date.

## Power Query
M scripts are in `powerquery/`. Load with `Home > Get data > Blank Query > Advanced Editor`, paste, change the folder path, then Close & Apply.

## DAX measures
File: [`dax/marketing_measures.dax`](../dax/marketing_measures.dax). Ratios built from base sums so channel totals are right (never average per-campaign ratios).

## Report pages and visuals
**Page 1:** cards (Spend, Revenue, ROAS, CAC, Conversion Rate); bar ROAS by channel; scatter spend vs revenue sized by conversions; monthly line spend vs revenue.
**Page 2:** campaign table with conditional formatting on ROAS (red < 2, amber 2-4, green > 4).

## Checksums - what your report must show (computed independently in Python)
| Check | Expected |
|---|---|
| Spend | `1916044` |
| Revenue | `8289765` |
| ROAS | `4.327` |
| CAC | `890.77` |

## Insights (from the data, computed independently)
```text
                     spend  revenue  roas      cac   cvr
channel                                                 
Email               332770  2830843  8.51   487.93  0.04
Affiliate           290504  2037707  7.01   516.91  0.04
Facebook/Instagram  339251  1226971  3.62  1056.86  0.03
Google Search       308989   919933  2.98  1202.29  0.05
YouTube             258285   735326  2.85  1388.63  0.02
Influencer          386245   538985  1.40  2701.01  0.02
```
**Recommendation pattern:** shift budget from low-ROAS channels (influencer, Google search here) to high-ROAS ones (email, affiliate), but check saturation: ROAS usually falls as spend rises. Run a holdout test before reallocating.


## Publishing notes
Publish to a workspace (Home > Publish), set scheduled refresh (needs a gateway if files are local), add RLS if regional managers should see only their data, and export a PDF/PNG of each page for your portfolio README (screenshots cannot be generated without Power BI Desktop - take them yourself).

## Interview discussion questions
1. Why did you model the data as a star schema?  2. Explain one measure line by line.  3. How did you validate your numbers?  4. What would you do if the totals did not match the source?  5. What recommendation would you give the business and why?
