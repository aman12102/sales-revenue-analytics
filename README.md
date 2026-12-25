# Sales and Revenue Performance Analytics
Star-schema sales data analysed with SQL, with DAX, Power Query and an Excel summary for a Power BI dashboard.

## Skills shown
| Skill | Where |
|---|---|
| PostgreSQL: joins, CTEs, subqueries, window functions | `sql/postgresql/` |
| Star schema and data-quality checks | `data/`, `sql/postgresql/` |
| Excel: INDEX-MATCH, VLOOKUP, XLOOKUP, SUMIFS, reconciliation | `excel/sales_mis_report.xlsx` |
| Python: Pandas, Seaborn, Matplotlib | `build.py`, `eda.py` |
| DAX and Power Query (not yet run in Power BI) | `powerbi/` |
| Requirements, data dictionary, UAT test cases | `docs/` |

![Exploratory charts](outputs/eda.png)

## Run
    pip install -r requirements.txt
    python build.py
    python excel_report.py
    python eda.py
    psql -d sales -f sql/postgresql/01_load.sql
    psql -d sales -f sql/postgresql/02_analysis.sql
    python -m pytest

## Data
**Synthetic**: 12,000 orders, 2024-2025 (seed 42), modelled on retail behaviour: festive-season peaks,
busier weekends, yearly growth, discounts and business bulk orders. Margins and regional weights were
chosen by the generator, so the findings show the method and say nothing about a real business.

`fact_sales` (one row per order) links to `dim_date`, `dim_product`, `dim_region`, `dim_segment`.

## Results (synthetic data, amounts in rupees)
- Revenue 215,633,853.73; profit 20,869,979.43; margin 9.7%
- 12,000 orders; average order value 17,969.49
- 2025 revenue against 2024: +3.9%
- Regional contribution: South 30.8%, North 27.3%, West 25.7%, East 16.2%
- Below-average margin: Cabinet 1.5%, Laptop 4.5%, Phone 8.8%
- Segment margins: Consumer 10.3%, Small Business 9.7%, Corporate 8.7%

All queries are in `sql/`; their outputs are in `outputs/`.

## Suggested actions (to be validated)
- Review Cabinet pricing and supplier cost
- Watch Laptop margin, since laptops are the largest source of revenue
- Investigate why East contributes least before changing targets

## Assumptions and limitations
- One product per order; sales are net of discount; profit is sales minus product cost
- No returns, taxes, shipping or currency conversion
- Queries in `sql/` run on SQLite; those in `sql/postgresql/` were run on PostgreSQL 16
- `XLOOKUP` needs Excel 2021 or Microsoft 365
- The Power BI dashboard is not built yet, and the DAX and Power Query have not been run;
  see `powerbi/BUILD_GUIDE.md`
