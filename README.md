# Sales and Revenue Performance Analytics
Star-schema sales data analysed with SQL, with DAX, Power Query and an Excel summary for a Power BI dashboard.

## Run
    pip install -r requirements.txt
    python build.py
    python -m pytest

## Data
**Synthetic**: 8,000 orders, 2024-2025 (seed 42). Product margins and regional weights were chosen by the
generator, so the findings show the method and say nothing about a real business.

`fact_sales` (one row per order) links to `dim_date`, `dim_product`, `dim_region`, `dim_segment`.

## Results (synthetic data, amounts in rupees)
- Revenue 281,182,503.50; profit 29,670,705.50; margin 10.6%
- 8,000 orders; average order value 35,147.81
- Regional contribution: North 30.2%, South 28.6%, West 23.9%, East 17.3%
- Below-average margin: Cabinet 2.2%, Laptop 8.2%
- Segment margins are similar (10.5% to 10.6%), so none stands out on margin

All queries are in `sql/`; their outputs are in `outputs/`.

## Suggested actions (to be validated)
- Review Cabinet pricing and supplier cost
- Watch Laptop margin, since laptops bring in most of the revenue
- Investigate why East contributes least before changing targets

## Assumptions and limitations
- One product per order; sales are net of discount; profit is sales minus product cost
- No returns, taxes, shipping or currency conversion
- The SQL is written for SQLite
- The Power BI dashboard is not built yet, and the DAX and Power Query have not been run;
  see `powerbi/BUILD_GUIDE.md`
