import pandas as pd

# Load the dataset
file_path = "data/raw/sales_data.csv"

df = pd.read_csv(file_path)
# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Check the data type after conversion
print("\nORDER DATE DATA TYPE")
print(df["Order_Date"].dtype)

# Check for invalid dates
print("\nINVALID DATES")
print(df["Order_Date"].isna().sum())

# Check for negative values
print("\nNEGATIVE VALUES")
print("Negative Quantity:", (df["Quantity"] < 0).sum())
print("Negative Revenue:", (df["Revenue"] < 0).sum())
print("Negative Profit:", (df["Profit"] < 0).sum())

# Create Profit Margin
df["Profit_Margin"] = (
    df["Profit"] / df["Revenue"] * 100
).round(2)

print("\nPROFIT MARGIN")
print(df["Profit_Margin"].describe())


print("=" * 50)
print("E-COMMERCE SALES DATA ANALYSIS")
print("=" * 50)

# 1. Dataset shape
print("\n1. DATASET SHAPE")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 2. Column names
print("\n2. COLUMNS")
print(df.columns.tolist())

# 3. First 5 rows
print("\n3. FIRST 5 ROWS")
print(df.head())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate rows
print("\n6. DUPLICATE ROWS")
print(df.duplicated().sum())

# 7. Basic statistics
print("\n7. BASIC STATISTICS")
print(df.describe())

# 8. Total revenue
print("\n8. TOTAL REVENUE")
print(f"₹{df['Revenue'].sum():,.2f}")

# 9. Total profit
print("\n9. TOTAL PROFIT")
print(f"₹{df['Profit'].sum():,.2f}")

# 10. Total quantity sold
print("\n10. TOTAL QUANTITY SOLD")
print(df["Quantity"].sum())
# ==========================================
# CATEGORY ANALYSIS
# ==========================================

category_analysis = (
    df.groupby("Category")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum"),
        Orders=("Order_ID", "count")
    )
    .sort_values("Total_Revenue", ascending=False)
)

print("\n" + "=" * 50)
print("CATEGORY ANALYSIS")
print("=" * 50)

print(category_analysis)

# ==========================================
# TOP 10 PRODUCTS
# ==========================================

product_analysis = (
    df.groupby("Product_Name")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum"),
        Orders=("Order_ID", "count")
    )
    .sort_values("Total_Revenue", ascending=False)
)

print("\n" + "=" * 50)
print("TOP 10 PRODUCTS BY REVENUE")
print("=" * 50)

print(product_analysis.head(10))


# ==========================================
# REGION ANALYSIS
# ==========================================

region_analysis = (
    df.groupby("Region")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Units_Sold=("Quantity", "sum"),
        Orders=("Order_ID", "count"),
        Customers=("Customer_ID", "nunique")
    )
    .sort_values("Total_Revenue", ascending=False)
)

print("\n" + "=" * 50)
print("REGION ANALYSIS")
print("=" * 50)

print(region_analysis)


# ==========================================
# MONTHLY SALES ANALYSIS
# ==========================================

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_analysis = (
    df.groupby("Month")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Profit=("Profit", "sum"),
        Orders=("Order_ID", "count"),
        Units_Sold=("Quantity", "sum")
    )
    .sort_index()
)

print("\n" + "=" * 50)
print("MONTHLY SALES ANALYSIS")
print("=" * 50)

print(monthly_analysis)
