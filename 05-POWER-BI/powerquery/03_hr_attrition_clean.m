let
    Source = Csv.Document(File.Contents("C:\\data-analyst-zero-to-industry\\05-POWER-BI\\data\\hr_attrition.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"employee_id", Int64.Type}, {"age", Int64.Type}, {"hire_date", type date}, {"years_at_company", type number}, {"monthly_income", type number}, {"job_satisfaction", Int64.Type}, {"performance_rating", Int64.Type}, {"distance_from_home_km", Int64.Type}}),
    HireYear = Table.AddColumn(Typed, "hire_year", each Date.Year([hire_date]), Int64.Type)
in
    HireYear