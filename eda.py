"""Exploratory charts with Seaborn. Run: python eda.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("data/fact_sales.csv")
for name in ["date", "product", "region"]:
    df = df.merge(pd.read_csv(f"data/dim_{name}.csv"), on=f"{name}_key")
df["margin_pct"] = 100 * (df.sales - df.cost) / df.sales
fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
heat = df.pivot_table(index="region", columns="month_number", values="sales", aggfunc="sum") / 1e5
sns.heatmap(heat, cmap="Blues", ax=axes[0], cbar_kws={"label": "INR lakh"})
axes[0].set_title("Revenue by region and month")
sns.boxplot(data=df, x="margin_pct", y="product", ax=axes[1])
axes[1].set_title("Order margin by product (%)")
fig.tight_layout()
fig.savefig("outputs/eda.png", dpi=120)
