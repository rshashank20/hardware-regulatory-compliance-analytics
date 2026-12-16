// Optional reusable query. Create a text parameter FolderPath ending with a backslash,
// then create a blank query named ImportComplianceCsv and paste this function.
// Invoke it with a filename without .csv and type columns using Transform > Data Type.
(name as text) as table =>
let
    Source = Csv.Document(File.Contents(FolderPath & name & ".csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
in Headers
