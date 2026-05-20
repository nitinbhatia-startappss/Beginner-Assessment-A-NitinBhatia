import pandas as pd

# 1. Loading data 

rows = []
with open("Python-Challenge/sales_data.csv", "r") as f:
    for line in f:
        line = line.strip()
        # Split into max 6 parts so address stays together
        parts = line.split(",", 5)
        rows.append(parts)

# First row is header, rest is data
df = pd.DataFrame(rows[1:], columns=rows[0])

# 2. Cleaning Data

# Drop rows where Order ID or Product is missing
df = df.replace("", pd.NA)
df = df.dropna(subset=["Order ID", "Product"])

# Convert Price Each to numeric
df["Price Each"] = pd.to_numeric(df["Price Each"], errors="coerce")

# Fill missing Price with mean price of that product
df["Price Each"] = df.groupby("Product")["Price Each"].transform(
    lambda x: x.fillna(x.mean())
)

# Fixing date format problems
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=False, format="mixed")

# 3. Analysis

# Converting Quantity to numeric
df["Quantity Ordered"] = pd.to_numeric(df["Quantity Ordered"], errors="coerce")

# Calculate total sales[QUANTITY * PRICE]
df["Total Sales"] = df["Quantity Ordered"] * df["Price Each"]

# Extracting Month
df["Month"] = df["Order Date"].dt.to_period("M")

# Monthly Revenue
monthly_revenue = df.groupby("Month")["Total Sales"].sum()

# Best Selling Product per Month (by Quantity)
best_product = df.groupby(["Month", "Product"])["Quantity Ordered"].sum()
best_product = best_product.groupby("Month").idxmax().apply(lambda x: x[1])

print("--- Monthly Revenue Report ---")
print(monthly_revenue)

print("\n--- Best Selling Product Per Month ---")
print(best_product)

# 4. Save cleaned data
df.to_csv("Python-Challenge/cleaned_sales.csv", index=False)
print("\nCleaned data saved to cleaned_sales.csv")