let
    Source = Csv.Document(File.Contents("C:\\data-analyst-zero-to-industry\\05-POWER-BI\\data\\dim_date.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"date", type date}, {"year", Int64.Type}, {"month_num", Int64.Type}, {"week_of_year", Int64.Type}, {"is_weekend", type logical}})
in
    Typed