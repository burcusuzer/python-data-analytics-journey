"""
Day 05: Filtering and Data Cleaning with pandas

Topics:
- Loading a CSV dataset
- Creating a calculated revenue column
- Filtering with single and multiple conditions
- Using AND, OR, and NOT EQUAL TO conditions
- Identifying missing values
- Handling missing values
- Recalculating derived columns
- Identifying and removing duplicate rows
- Resetting the index
- Sorting filtered results
"""

import pandas as pd


# 1. Load the Dataset
print("\n--- 1. Load the Dataset ---")

df = pd.read_csv("datasets/sales_data_dirty.csv")

print(df.head())


# 2. Create the Revenue Column
print("\n--- 2. Create the Revenue Column ---")

df["revenue"] = df["quantity"] * df["unit_price"]

print(df)


# 3. Filter with a Single Condition
print("\n--- 3. Revenue Greater Than 20,000 TRY ---")

high_revenue_sales = df[df["revenue"] > 20000]

print(high_revenue_sales)


# 4. Filter with AND
print("\n--- 4. Electronics AND Revenue Greater Than 20,000 TRY ---")

high_revenue_electronics = df[
    (df["category"] == "Electronics") &
    (df["revenue"] > 20000)
]

print(high_revenue_electronics)


# 5. Filter with OR
print("\n--- 5. Accessories OR Quantity Greater Than 5 ---")

accessories_or_high_quantity = df[
    (df["category"] == "Accessories") |
    (df["quantity"] > 5)
]

print(accessories_or_high_quantity)


# 6. Filter with NOT EQUAL TO
print("\n--- 6. Non-Electronics Sales ---")

non_electronics_sales = df[
    df["category"] != "Electronics"
]

print(non_electronics_sales)


# 7. Identify Missing Values
print("\n--- 7. Missing Values ---")

print(df.isnull().sum())


# 8. Handle Missing Values
print("\n--- 8. Handle Missing Values ---")

df["quantity"] = df["quantity"].fillna(0)

# Revenue depends on quantity, so recalculate it after cleaning.
df["revenue"] = df["quantity"] * df["unit_price"]

print(df.isnull().sum())


# 9. Identify and Remove Duplicate Rows
print("\n--- 9. Duplicate Rows ---")

print("Duplicates before cleaning:")
print(df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)

print("\nDuplicates after cleaning:")
print(df.duplicated().sum())


# 10. Analyst Challenge
print("\n--- 10. High-Value Electronics Sales ---")

electronics_high_value = (
    df[
        (df["category"] == "Electronics") &
        (df["revenue"] >= 20000)
    ]
    .sort_values(by="revenue", ascending=False)
    .reset_index(drop=True)
)

print(electronics_high_value)


# Final Data Quality Check
print("\n--- Final Data Quality Check ---")

print("Missing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())
