import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
file_path = "data/raw/sales_data.csv"
df = pd.read_csv(file_path)

# Convert date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Create Month column
df["Month"] = df["Order_Date"].dt.to_period("M")

# Monthly revenue
monthly_sales = (
    df.groupby("Month")["Revenue"]
    .sum()
)

# Convert Period to string for plotting
monthly_sales.index = monthly_sales.index.astype(str)

# Create chart
plt.figure(figsize=(14, 7))

sns.lineplot(
    x=monthly_sales.index,
    y=monthly_sales.values,
    marker="o",
    linewidth=2.5
)

plt.title(
    "Monthly Revenue Trend",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Month")
plt.ylabel("Revenue (₹)")

plt.xticks(rotation=45)

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/monthly_revenue_trend.png",
    dpi=300
)

plt.show()


# ==========================================
# CATEGORY REVENUE CHART
# ==========================================

category_sales = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values,
    hue=category_sales.index,
    palette="viridis",
    legend=False
)

plt.title(
    "Revenue by Category",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Category")
plt.ylabel("Revenue (₹)")

plt.tight_layout()

plt.savefig(
    "reports/revenue_by_category.png",
    dpi=300
)

plt.show()

# ==========================================
# CATEGORY REVENUE CHART
# ==========================================

category_sales = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_sales.index,
    y=category_sales.values,
    hue=category_sales.index,
    palette="viridis",
    legend=False
)

plt.title(
    "Revenue by Category",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Category")
plt.ylabel("Revenue (₹)")

plt.tight_layout()

plt.savefig(
    "reports/revenue_by_category.png",
    dpi=300
)

plt.show()
