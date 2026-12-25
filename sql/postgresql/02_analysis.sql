-- 1. Top 3 products in each region (CTE and window function)
WITH product_region AS (
    SELECT r.region, p.product, SUM(f.sales) AS revenue
    FROM fact_sales f JOIN dim_region r USING (region_key) JOIN dim_product p USING (product_key)
    GROUP BY r.region, p.product),
ranked AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY region ORDER BY revenue DESC) AS rank_in_region
    FROM product_region)
SELECT * FROM ranked WHERE rank_in_region <= 3 ORDER BY region, rank_in_region;

-- 2. Running revenue within each year
SELECT d.year, d.month, SUM(f.sales) AS revenue,
       SUM(SUM(f.sales)) OVER (PARTITION BY d.year ORDER BY d.month) AS year_to_date
FROM fact_sales f JOIN dim_date d USING (date_key)
GROUP BY d.year, d.month ORDER BY d.month;

-- 3. Products with margin below the overall margin (subquery)
SELECT p.product, ROUND(100 * SUM(f.sales - f.cost) / SUM(f.sales), 1) AS margin_pct
FROM fact_sales f JOIN dim_product p USING (product_key)
GROUP BY p.product
HAVING SUM(f.sales - f.cost) / SUM(f.sales) < (SELECT SUM(sales - cost) / SUM(sales) FROM fact_sales)
ORDER BY margin_pct;

-- 4. Data-quality checks: every result should be 0
SELECT COUNT(*) FILTER (WHERE sales <= 0) AS bad_sales,
       COUNT(*) FILTER (WHERE cost <= 0) AS bad_cost,
       COUNT(*) FILTER (WHERE discount NOT BETWEEN 0 AND 0.5) AS bad_discount
FROM fact_sales;
