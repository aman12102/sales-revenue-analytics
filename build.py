"""Generate synthetic star-schema data, run the SQL analysis, export results. Run: python build.py"""
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

TABLES = ["dim_date", "dim_product", "dim_region", "dim_segment", "fact_sales"]


def make_tables(seed: int = 42, n: int = 12000) -> dict:
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2024-01-01", "2025-12-31")
    dim_date = pd.DataFrame({"date_key": dates.strftime("%Y%m%d").astype(int), "date": dates.strftime("%Y-%m-%d"),
                             "year": dates.year, "month_number": dates.month, "month": dates.strftime("%Y-%m")})
    # name, category, list price, margin, relative popularity
    products = [("Laptop", "Electronics", 52990, .09, 6), ("Phone", "Electronics", 18999, .13, 13),
                ("Headphones", "Electronics", 2499, .30, 18), ("Desk", "Furniture", 8499, .21, 7),
                ("Chair", "Furniture", 5299, .25, 11), ("Cabinet", "Furniture", 7499, .05, 4),
                ("Notebook Pack", "Stationery", 349, .34, 21), ("Pen Set", "Stationery", 249, .40, 20)]
    dim_product = pd.DataFrame([(i, *p[:4]) for i, p in enumerate(products, 1)],
                               columns=["product_key", "product", "category", "list_price", "base_margin"])
    dim_region = pd.DataFrame({"region_key": [1, 2, 3, 4], "region": ["North", "South", "East", "West"]})
    dim_segment = pd.DataFrame({"segment_key": [1, 2, 3], "segment": ["Consumer", "Corporate", "Small Business"]})
    # festive peak, busier weekends and about 12% growth in 2025
    season = np.array([.90, .85, 1.05, .90, .85, .90, .95, 1.05, 1.0, 1.35, 1.45, 1.10])
    weight = season[dates.month - 1] * np.where(dates.day_of_week >= 5, 1.2, 1.0) * np.where(dates.year == 2025, 1.12, 1.0)
    date_key = np.sort(rng.choice(dim_date.date_key, n, p=weight / weight.sum()))
    popularity = np.array([p[4] for p in products], float)
    product = rng.choice(np.arange(1, 9), n, p=popularity / popularity.sum())
    region = rng.choice([1, 2, 3, 4], n, p=[.29, .30, .16, .25])
    segment = rng.choice([1, 2, 3], n, p=[.68, .12, .20])
    qty = np.where(segment == 1, rng.geometric(0.7, n).clip(1, 4), rng.integers(1, 9, n))
    festive = np.isin((date_key // 100) % 100, [10, 11])
    discount = rng.choice([0, .05, .10, .15], n, p=[.55, .22, .16, .07]) + np.where(festive, .03, 0)
    price = dim_product.list_price.to_numpy()[product - 1]
    margin = dim_product.base_margin.to_numpy()[product - 1]
    sales = (qty * price * (1 - discount)).round(2)
    cost = (qty * price * (1 - margin) * rng.normal(1, .015, n)).round(2)
    fact = pd.DataFrame({"order_id": np.arange(100001, 100001 + n), "date_key": date_key,
                         "product_key": product, "region_key": region, "segment_key": segment,
                         "quantity": qty, "discount": discount.round(2), "sales": sales, "cost": cost})
    return dict(zip(TABLES, [dim_date, dim_product, dim_region, dim_segment, fact]))


JOIN = """FROM fact_sales f
JOIN dim_date d USING(date_key) JOIN dim_product p USING(product_key)
JOIN dim_region r USING(region_key) JOIN dim_segment s USING(segment_key)"""
MEASURES = """ROUND(SUM(f.sales),2) AS revenue, ROUND(SUM(f.sales-f.cost),2) AS profit,
ROUND(100.0*SUM(f.sales-f.cost)/SUM(f.sales),1) AS margin_pct"""


def group_sql(column):
    return f"SELECT {column},\n{MEASURES}\n{JOIN}\nGROUP BY {column}\nORDER BY revenue DESC;\n"


QUERIES = {
    "kpis": f"SELECT {MEASURES},\nCOUNT(DISTINCT f.order_id) AS orders,\nROUND(SUM(f.sales)/COUNT(DISTINCT f.order_id),2) AS avg_order_value\n{JOIN};\n",
    "region_contribution": f"""SELECT r.region, ROUND(SUM(f.sales),2) AS revenue,
ROUND(100.0*SUM(f.sales)/SUM(SUM(f.sales)) OVER (),1) AS contribution_pct
{JOIN}
GROUP BY r.region
ORDER BY revenue DESC;
""",
    "monthly_trend": f"""WITH m AS (SELECT d.month, SUM(f.sales) AS revenue {JOIN} GROUP BY d.month)
SELECT month, ROUND(revenue,2) AS revenue,
ROUND(100.0*(revenue/LAG(revenue) OVER (ORDER BY month)-1),1) AS mom_change_pct
FROM m ORDER BY month;
""",
    "by_product": group_sql("p.product"),
    "by_segment": group_sql("s.segment"),
    "underperforming_products": f"""SELECT p.product,
{MEASURES}
{JOIN}
GROUP BY p.product
HAVING SUM(f.sales-f.cost)/SUM(f.sales) <
       (SELECT SUM(sales-cost)/SUM(sales) FROM fact_sales)
ORDER BY margin_pct;
""",
}


def run(tables):
    con = sqlite3.connect(":memory:")
    for name, df in tables.items():
        df.to_sql(name, con, index=False)
    results = {name: pd.read_sql(q, con) for name, q in QUERIES.items()}
    con.close()
    return results


def main():
    tables = make_tables()
    for name, df in tables.items():
        df.to_csv(f"data/{name}.csv", index=False)
    results = run(tables)
    with pd.ExcelWriter("outputs/sales_summary.xlsx") as xl:
        for name, df in results.items():
            Path(f"sql/{name}.sql").write_text(QUERIES[name])
            df.to_csv(f"outputs/{name}.csv", index=False)
            df.to_excel(xl, sheet_name=name[:31], index=False)
    for name, df in results.items():
        print(f"\n== {name}\n{(df.tail(4) if name == 'monthly_trend' else df).to_string(index=False)}")


if __name__ == "__main__":
    main()
