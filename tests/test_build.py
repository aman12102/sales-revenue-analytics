from build import make_tables, run


def test_star_schema_keys():
    t = make_tables()
    for dim, key in [("dim_date", "date_key"), ("dim_product", "product_key"),
                     ("dim_region", "region_key"), ("dim_segment", "segment_key")]:
        assert t[dim][key].is_unique and t["fact_sales"][key].isin(t[dim][key]).all()


def test_sql_matches_pandas():
    t = make_tables()
    r, total = run(t), t["fact_sales"].sales.sum()
    assert abs(r["kpis"].revenue[0] - total) < 0.01
    assert abs(r["monthly_trend"].revenue.sum() - total) < 1
    assert abs(r["region_contribution"].contribution_pct.sum() - 100) <= 0.2
