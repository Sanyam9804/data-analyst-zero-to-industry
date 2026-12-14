let
    Source = Csv.Document(File.Contents("C:\\data-analyst-zero-to-industry\\05-POWER-BI\\data\\churn.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"tenure_months", Int64.Type}, {"monthly_charges", type number}, {"total_charges", type number}, {"support_tickets_6m", Int64.Type}, {"days_since_last_login", Int64.Type}, {"start_date", type date}}),
    NoReason = Table.ReplaceValue(Typed, null, "Still active", Replacer.ReplaceValue, {"churn_reason"})
in
    NoReason