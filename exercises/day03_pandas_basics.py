"""
Day 03: pandas Basics

Topics:
- Creating a DataFrame
- Adding calculated columns
- Aggregation methods
- Identifying top-performing rows
- Boolean filtering
- Dataset inspection
- Business summary
"""

import pandas as pd


# 1. Create a Sales DataFrame
sales_data = {
    "product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "unit_price": [30000, 750, 1500, 8000],
    "quantity": [2, 10, 5, 3],
}

df = pd.DataFrame(sales_data)

print("--- ORIGINAL SALES DATA ---")
print(df)


# 2. Add a Revenue Column
df["revenue"] = df["unit_price"] * df["quantity"]

print("\n--- SALES DATA WITH REVENUE ---")
print(df)


# 3. Calculate Summary Metrics
total_revenue = df["revenue"].sum()
average_revenue = df["revenue"].mean()

print("\n--- SUMMARY METRICS ---")
print(f"Total revenue: {total_revenue:,.2f} TRY")
print(f"Average revenue per product: {average_revenue:,.2f} TRY")


# 4. Identify the Top-Performing Product
top_product = df.loc[df["revenue"].idxmax()]

print("\n--- TOP-PERFORMING PRODUCT ---")
print(top_product)


# 5. Filter Products Above Average Revenue
high_revenue_products = df[df["revenue"] > average_revenue]

print("\n--- PRODUCTS ABOVE AVERAGE REVENUE ---")
print(high_revenue_products)


# 6. Filter Products by Quantity
high_quantity_products = df[df["quantity"] >= 5]

print("\n--- PRODUCTS WITH AT LEAST FIVE UNITS SOLD ---")
print(high_quantity_products)


# 7. Inspect the Dataset
print("\n--- DATASET OVERVIEW ---")
print("First five rows:")
print(df.head())

print(f"Dataset shape: {df.shape}")
print(f"Column names: {list(df.columns)}")


# 8. Review Data Types and Missing Values
print("\n--- DATAFRAME INFORMATION ---")
df.info()


# 9. Review Summary Statistics
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())


# 10. Business Summary
print("\n--- SALES PERFORMANCE SUMMARY ---")
print(f"Total revenue: {total_revenue:,.2f} TRY")
print(f"Average revenue per product: {average_revenue:,.2f} TRY")
print(f"Top product: {top_product['product']}")
print(f"Top product revenue: {top_product['revenue']:,.2f} TRY")
print(f"Products above average revenue: {len(high_revenue_products)}")
print(f"Products with at least five units sold: {len(high_quantity_products)}")
