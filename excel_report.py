"""Build the Excel MIS report with live formulas. Run: python excel_report.py"""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font

fact = pd.read_csv("data/fact_sales.csv")
products = pd.read_csv("data/dim_product.csv")[["product_key", "product", "category"]]
regions = pd.read_csv("data/dim_region.csv")
n = len(fact) + 1
wb = Workbook()


def sheet(title, rows, widths=18):
    ws = wb.create_sheet(title)
    for row in rows:
        ws.append(row)
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for col in "ABCDEFGHIJKL":
        ws.column_dimensions[col].width = widths
    return ws


wb.remove(wb.active)
sheet("Products", [list(products.columns)] + products.values.tolist())
sheet("Regions", [list(regions.columns)] + regions.values.tolist())
data = sheet("Data", [["order_id", "product_key", "region_key", "sales", "cost", "product", "region"]])
for i, r in enumerate(fact.itertuples(), 2):
    data.append([r.order_id, r.product_key, r.region_key, r.sales, r.cost,
                 f"=INDEX(Products!$B$2:$B$9,MATCH(B{i},Products!$A$2:$A$9,0))",
                 f"=VLOOKUP(C{i},Regions!$A$2:$B$5,2,FALSE)"])

mis = sheet("MIS_Summary", [["region", "orders", "revenue", "profit", "margin"]])
for i, name in enumerate(regions.region, 2):
    mis.append([name, f"=COUNTIFS(Data!$G$2:$G${n},A{i})",
                f"=SUMIFS(Data!$D$2:$D${n},Data!$G$2:$G${n},A{i})",
                f"=C{i}-SUMIFS(Data!$E$2:$E${n},Data!$G$2:$G${n},A{i})", f"=IFERROR(D{i}/C{i},0)"])
    mis[f"C{i}"].number_format = mis[f"D{i}"].number_format = "#,##0"
    mis[f"E{i}"].number_format = "0.0%"

source = pd.read_csv("outputs/region_contribution.csv")
rec = sheet("Reconciliation", [["region", "sql_revenue", "excel_revenue", "difference", "status"]])
for i, r in enumerate(source.itertuples(), 2):
    rec.append([r.region, r.revenue,
                f"=INDEX(MIS_Summary!$C$2:$C$5,MATCH(A{i},MIS_Summary!$A$2:$A$5,0))",
                f"=C{i}-B{i}", f'=IF(ABS(D{i})<1,"Matched","Check")'])

look = sheet("Lookup", [["order_id (type here)", "sales"]])
look.append([int(fact.order_id.iloc[0]),
             f'=_xlfn.XLOOKUP(A2,Data!$A$2:$A${n},Data!$D$2:$D${n},"Not found")'])
wb.save("excel/sales_mis_report.xlsx")
