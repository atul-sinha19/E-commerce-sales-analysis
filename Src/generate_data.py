import pandas as pd
import numpy as np

# Reproducible random data
np.random.seed(42)

# Number of orders
n = 5000

# Product information
products = {
    "Laptop": ("Electronics", 700),
    "Smartphone": ("Electronics", 500),
    "Headphones": ("Electronics", 80),
    "Keyboard": ("Electronics", 50),
    "Office Chair": ("Furniture", 180),
    "Desk": ("Furniture", 250),
    "Backpack": ("Accessories", 60),
    "Watch": ("Accessories", 150),
    "Shoes": ("Fashion", 90),
    "T-Shirt": ("Fashion", 30),
}

product_names = list(products.keys())

# Generate data
data = {
    "Order_ID": [f"ORD{i:05d}" for i in range(1, n + 1)],
    "Order_Date": pd.date_range(
        start="2024-01-01",
        end="2025-12-31",
        periods=n
    ),
    "Customer_ID": [
        f"CUST{np.random.randint(1, 1501):04d}"
        for _ in range(n)
    ],
    "Product_Name": np.random.choice(
        product_names,
        size=n
    ),
    "Quantity": np.random.randint(1, 6, size=n),
    "Discount": np.random.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        size=n
    ),
    "Region": np.random.choice(
        ["North", "South", "East", "West"],
        size=n
    ),
    "Payment_Method": np.random.choice(
        ["Credit Card", "Debit Card", "UPI", "Cash on Delivery"],
        size=n
    ),
}

df = pd.DataFrame(data)

# Add product ID
df["Product_ID"] = df["Product_Name"].map(
    {name: f"P{i+1:03d}" for i, name in enumerate(product_names)}
)

# Add category
df["Category"] = df["Product_Name"].map(
    {name: info[0] for name, info in products.items()}
)

# Add unit price
df["Unit_Price"] = df["Product_Name"].map(
    {name: info[1] for name, info in products.items()}
)

# Calculate revenue
df["Revenue"] = (
    df["Quantity"]
    * df["Unit_Price"]
    * (1 - df["Discount"])
)

# Calculate estimated profit
df["Profit"] = (
    df["Revenue"] * np.random.uniform(0.10, 0.30, size=n)
)

# Round monetary values
df["Unit_Price"] = df["Unit_Price"].round(2)
df["Revenue"] = df["Revenue"].round(2)
df["Profit"] = df["Profit"].round(2)

# Save dataset
output_path = "data/raw/sales_data.csv"

df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: {output_path}")

print("\nFirst 5 rows:")
print(df.head())
