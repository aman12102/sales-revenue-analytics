-- Run from the project folder:  psql -d sales -f sql/postgresql/01_load.sql
\set ON_ERROR_STOP on
DROP TABLE IF EXISTS fact_sales, dim_date, dim_product, dim_region, dim_segment;
CREATE TABLE dim_date (date_key INT PRIMARY KEY, date DATE, year INT, month_number INT, month TEXT);
CREATE TABLE dim_product (product_key INT PRIMARY KEY, product TEXT, category TEXT, list_price NUMERIC, base_margin NUMERIC);
CREATE TABLE dim_region (region_key INT PRIMARY KEY, region TEXT);
CREATE TABLE dim_segment (segment_key INT PRIMARY KEY, segment TEXT);
CREATE TABLE fact_sales (
    order_id INT PRIMARY KEY,
    date_key INT REFERENCES dim_date, product_key INT REFERENCES dim_product,
    region_key INT REFERENCES dim_region, segment_key INT REFERENCES dim_segment,
    quantity INT CHECK (quantity > 0), discount NUMERIC, sales NUMERIC(14,2), cost NUMERIC(14,2));
\copy dim_date FROM 'data/dim_date.csv' CSV HEADER
\copy dim_product FROM 'data/dim_product.csv' CSV HEADER
\copy dim_region FROM 'data/dim_region.csv' CSV HEADER
\copy dim_segment FROM 'data/dim_segment.csv' CSV HEADER
\copy fact_sales FROM 'data/fact_sales.csv' CSV HEADER
CREATE INDEX ON fact_sales (date_key);
