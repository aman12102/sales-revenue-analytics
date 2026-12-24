SELECT ROUND(SUM(f.sales),2) AS revenue, ROUND(SUM(f.sales-f.cost),2) AS profit,
ROUND(100.0*SUM(f.sales-f.cost)/SUM(f.sales),1) AS margin_pct,
COUNT(DISTINCT f.order_id) AS orders,
ROUND(SUM(f.sales)/COUNT(DISTINCT f.order_id),2) AS avg_order_value
FROM fact_sales f
JOIN dim_date d USING(date_key) JOIN dim_product p USING(product_key)
JOIN dim_region r USING(region_key) JOIN dim_segment s USING(segment_key);
