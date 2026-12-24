SELECT r.region, ROUND(SUM(f.sales),2) AS revenue,
ROUND(100.0*SUM(f.sales)/SUM(SUM(f.sales)) OVER (),1) AS contribution_pct
FROM fact_sales f
JOIN dim_date d USING(date_key) JOIN dim_product p USING(product_key)
JOIN dim_region r USING(region_key) JOIN dim_segment s USING(segment_key)
GROUP BY r.region
ORDER BY revenue DESC;
