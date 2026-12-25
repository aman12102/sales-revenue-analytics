# Reporting requirements (project scope I set; no external client)
| ID | Question the report must answer | KPI definition |
|---|---|---|
| R1 | How much are we selling and earning? | Revenue = sum of net sales; Profit = sales - cost |
| R2 | Which regions contribute most? | Region revenue / total revenue |
| R3 | How is revenue trending? | Month-over-month % change |
| R4 | Which products underperform? | Product margin below overall margin |

## Data dictionary (fact_sales)
| Column | Meaning |
|---|---|
| order_id | One order, one product |
| date_key, product_key, region_key, segment_key | Links to the dimension tables |
| quantity | Units |
| discount | Fraction off list price |
| sales | Net amount in INR |
| cost | Product cost in INR |
