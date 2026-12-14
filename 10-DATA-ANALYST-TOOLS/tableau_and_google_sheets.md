# Tableau Fundamentals and Google Sheets (practical notes)

> Not validated here: Tableau and Google Sheets were not available when this repo was built. These are tested-in-principle steps; use them with the same datasets (CSV).

## Tableau Public / Desktop - first dashboard in 30 minutes
1. Connect: *Connect > Text file* > `05-POWER-BI/data/fact_sales.csv` (and `dim_product.csv`, `dim_customer.csv`); drag tables to the canvas and relate on the keys (product_id, customer_id).
2. Dimensions (blue) vs Measures (green). Drag `order_date` to Columns and choose Month; drag `net_revenue` to Rows -> line chart.
3. Calculated field: `Margin %` = `SUM([profit]) / SUM([net_revenue])`. Filter status != Cancelled (right-click > Filter).
4. Build 3 sheets: Monthly revenue (line), Revenue by region (bar, sorted), Category share (treemap).
5. Dashboard: drag sheets onto a canvas, add filters (category, year) with "Apply to worksheets > all using this data source", add a KPI text card.
6. Publish to Tableau Public (data becomes public - use only synthetic data). 
Concepts that map from Power BI: relationship -> relationship, DAX measure -> calculated field/LOD (`{FIXED [region] : SUM([net_revenue])}`), slicer -> filter, bookmark -> story/actions.

## Google Sheets for analysts
- Import: File > Import (CSV). Share with comment/view access.
- Same formulas as Excel: `SUMIFS, COUNTIFS, XLOOKUP, INDEX/MATCH, IFERROR, TEXT`. Extras: `=QUERY(A1:J, "select D, sum(O) where I = 'Electronics' group by D order by sum(O) desc label sum(O) 'Revenue'")`, `=ARRAYFORMULA(...)`, `=IMPORTRANGE(url, "Sheet1!A:D")`, `=UNIQUE()`, `=FILTER()`, `=SORT()`.
- Pivot tables: Insert > Pivot table; charts: Insert > Chart; slicers: Data > Add a slicer.
- Collaboration: comments, version history, protected ranges. Automations: Apps Script (JavaScript) for scheduled emails.
- Limits: slower beyond ~100k rows; use BigQuery/SQL for larger data.
