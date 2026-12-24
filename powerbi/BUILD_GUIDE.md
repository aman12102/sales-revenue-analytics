# Build the dashboard (Power BI Desktop)
1. Load the four `dim_` CSV files with Get data > Text/CSV. Load the fact table with `load_fact_sales.pq`
   (Blank query > Advanced Editor) and name it `fact_sales`.
2. In Model view, relate each dimension key to `fact_sales` (one-to-many, single direction).
3. Set `dim_date[date]` to Date type and mark `dim_date` as the date table.
4. Add the measures from `measures.dax` one at a time.
5. Overview page: cards (Revenue, Profit, Margin %, Average Order Value), line chart of Revenue by
   dim_date[date] (month level), bar charts by region and segment, slicers for year and category.
6. Product page: matrix of product with Revenue, Profit, Margin %, Below Average Margin. Highlight "Yes".
7. Drill-through: add a detail page, drag `product`, `region` and `segment` into its drill-through field.
8. Save as `sales_dashboard.pbix` and add screenshots to the repository.
