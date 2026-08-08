"""
Day 04: Data Exploration with pandas

Topics:
- Loading CSV data
- Inspecting a dataset
- Adding calculated columns
- Sorting values
- Grouping data
- Aggregation methods
- count() vs size()
- Multiple aggregations with agg()
- Product performance ranking
- Business summary
"""

import pandas as pd


# 1. Load the Dataset
df = pd.read_csv("datasets/sales_data.csv")

print("--- LOADED SALES DATA ---")
print(df.head())


# 2. Inspect the Dataset
print("\n--- DATASET OVERVIEW ---")
print(f"Dataset shape: {df.shape}")
print(f"Column names: {list(df.columns)}")

print("\n--- DATAFRAME INFORMATION ---")
df.info()


# 3. Add a Revenue Column
df["revenue"] = df["quantity"] * df["unit_price"]

print("\n--- SALES DATA WITH REVENUE ---")
print(df)


# 4. Sort Sales by Revenue
sorted_by_revenue = df.sort_values(by="revenue", ascending=False)

print("\n--- SALES SORTED BY REVENUE ---")
print(sorted_by_revenue)


# 5. Calculate Total Revenue by Category
revenue_by_category = (
    df.groupby("category")["revenue"]
    .sum()
    .reset_index(name="total_revenue")
)

print("\n--- TOTAL REVENUE BY CATEGORY ---")
print(revenue_by_category)


# 6. Calculate Average Unit Price by Category
unit_price_per_category = (
    df.groupby("category")["unit_price"]
    .mean()
    .reset_index(name="average_unit_price")
)

print("\n--- AVERAGE UNIT PRICE BY CATEGORY ---")
print(unit_price_per_category)


# 7. Count Sales Records by Category
sales_records_by_category = (
    df.groupby("category")
    .size()
    .reset_index(name="sales_records")
)

print("\n--- SALES RECORDS BY CATEGORY ---")
print(sales_records_by_category)


# 8. Calculate Multiple Aggregations
category_summary = (
    df.groupby("category")
    .agg(
        total_revenue=("revenue", "sum"),
        average_revenue=("revenue", "mean"),
        sales_records=("revenue", "size")
    )
    .reset_index()
)

print("\n--- CATEGORY SUMMARY ---")
print(category_summary)


# 9. Analyze and Rank Product Performance
product_summary = (
    df.groupby("product")
    .agg(
        total_revenue=("revenue", "sum"),
        average_quantity=("quantity", "mean")
    )
    .reset_index()
)

product_summary_sorted = (
    product_summary
    .sort_values(by="total_revenue", ascending=False)
    .reset_index(drop=True)
)

print("\n--- PRODUCT PERFORMANCE RANKING ---")
print(product_summary_sorted)


# 10. Business Summary
total_revenue = df["revenue"].sum()
top_category = revenue_by_category.loc[revenue_by_category["total_revenue"].idxmax()]
top_product = product_summary_sorted.iloc[0]

print("\n--- SALES EXPLORATION SUMMARY ---")
print(f"Total revenue: {total_revenue:,.2f} TRY")
print(f"Top category: {top_category['category']}")
print(f"Top category revenue: {top_category['total_revenue']:,.2f} TRY")
print(f"Top product: {top_product['product']}")
print(f"Top product revenue: {top_product['total_revenue']:,.2f} TRY")
print(f"Top product average quantity sold: {top_product['average_quantity']:.1f}")

