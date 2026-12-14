let
    // Change the folder path to where you cloned the repo
    Source   = Csv.Document(File.Contents("C:\\data-analyst-zero-to-industry\\05-POWER-BI\\data\\fact_sales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed    = Table.TransformColumnTypes(Promoted, {{"sale_id", Int64.Type}, {"order_id", Int64.Type}, {"order_date", type date}, {"customer_id", Int64.Type}, {"product_id", Int64.Type}, {"employee_id", Int64.Type}, {"channel", type text}, {"status", type text}, {"quantity", Int64.Type}, {"unit_price", type number}, {"discount_pct", Int64.Type}, {"gross_revenue", type number}, {"discount_amount", type number}, {"net_revenue", type number}, {"cost", type number}, {"profit", type number}})
in
    Typed