WITH m AS (SELECT d.month, SUM(f.sales) AS revenue FROM fact_sales f
JOIN dim_date d USING(date_key) JOIN dim_product p USING(product_key)
JOIN dim_region r USING(region_key) JOIN dim_segment s USING(segment_key) GROUP BY d.month)
SELECT month, ROUND(revenue,2) AS revenue,
ROUND(100.0*(revenue/LAG(revenue) OVER (ORDER BY month)-1),1) AS mom_change_pct
FROM m ORDER BY month;
