"""
Day 02: Operators and Conditional Logic

Topics:
- Arithmetic and comparison operators
- Boolean variables
- if, elif, and else
- Logical operators
- String methods
- Multiple product analysis
"""

# 1. Product Inputs
product_name = "Wireless Headphones"
unit_price = 750
quantity = 10
unit_cost = 480
sales_target = 12000


# 2. Business Calculations
revenue = unit_price * quantity
total_cost = unit_cost * quantity
profit = revenue - total_cost
profit_margin = profit / revenue * 100

print("--- PRODUCT PERFORMANCE ---")
print(f"Product: {product_name}")
print(f"Revenue: {revenue:,.2f} TRY")
print(f"Total cost: {total_cost:,.2f} TRY")
print(f"Profit: {profit:,.2f} TRY")
print(f"Profit margin: {profit_margin:.1f}%")


# 3. Performance Evaluation
print("\n--- PERFORMANCE STATUS ---")

if revenue >= sales_target and profit_margin >= 20:
    print("The sales target was reached and profitability is strong.")
elif revenue >= sales_target:
    print("The sales target was reached, but the profit margin is low.")
elif profit > 0:
    print("The product is profitable, but revenue is below target.")
else:
    print("The product is operating at a loss.")


# 4. Boolean Variables
target_reached = revenue >= sales_target
profitable = profit > 0
high_margin = profit_margin >= 30
low_sales = revenue < sales_target

print("\n--- BOOLEAN CHECKS ---")
print(f"Target reached: {target_reached}")
print(f"Product profitable: {profitable}")
print(f"High profit margin: {high_margin}")
print(f"Revenue below target: {low_sales}")


# 5. Logical Operators
print("\n--- MANAGEMENT RULES ---")

if target_reached or high_margin:
    print("The product deserves management attention.")

if profitable and high_margin:
    print("The product has strong profitability.")

if not target_reached:
    print("The sales target has not been reached yet.")

if not profitable:
    print("The product is operating at a loss and requires review.")
elif low_sales:
    print("The product is profitable, but sales should be increased.")
else:
    print("The product is meeting its target.")


# 6. Product Category Check
product_sku = "CAT-ELEC-883"
is_electronics = product_sku.startswith("CAT-ELEC")

print("\n--- PRODUCT CATEGORY ---")
print(f"Product SKU: {product_sku}")
print(f"Electronics category: {is_electronics}")


# 7. Multiple Product Analysis
products = [
    ["Wireless Headphones", 750, 10, 480],
    ["Smart Watch", 2500, 8, 1800],
    ["Phone Case", 300, 50, 110],
]

sales_target = 12000

print("\n--- MULTIPLE PRODUCT ANALYSIS ---")

for product in products:
    product_name = product[0]
    unit_price = product[1]
    quantity = product[2]
    unit_cost = product[3]

    revenue = unit_price * quantity
    total_cost = unit_cost * quantity
    profit = revenue - total_cost
    profit_margin = profit / revenue * 100

    print(f"\nProduct: {product_name}")
    print(f"Revenue: {revenue:,.2f} TRY")
    print(f"Profit: {profit:,.2f} TRY")
    print(f"Profit margin: {profit_margin:.1f}%")

    if revenue >= sales_target and profit_margin >= 20:
        print("Status: Target reached and profitability is strong.")
    elif revenue >= sales_target:
        print("Status: Target reached, but the profit margin is low.")
    elif profit > 0:
        print("Status: Profitable, but sales should be increased.")
    else:
        print("Status: Operating at a loss.")
