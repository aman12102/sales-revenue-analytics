let
    // Set this to the folder where you saved the data files
    Source = Csv.Document(File.Contents("C:\data\fact_sales.csv"), [Delimiter = ",", Encoding = 65001]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Headers, {{"order_id", Int64.Type}, {"date_key", Int64.Type},
        {"product_key", Int64.Type}, {"region_key", Int64.Type}, {"segment_key", Int64.Type},
        {"quantity", Int64.Type}, {"discount", type number}, {"sales", Currency.Type},
        {"cost", Currency.Type}}, "en-US")
in
    Typed
