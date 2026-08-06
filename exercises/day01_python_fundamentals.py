"""
Day 01: Python Fundamentals

Topics:
- Variables and data types
- Basic business calculations
- Lists and list methods
- Conditional statements
- For loops
"""

# 1. Variables and Data Types
first_name = "Burcu"
city = "Izmir"
country = "Türkiye"
target_role = "Data Analyst"
years_of_experience = 11
remote_preference = True

print("--- CANDIDATE PROFILE ---")
print(f"Name: {first_name}")
print(f"Location: {city}, {country}")
print(f"Target role: {target_role}")
print(f"Years of experience: {years_of_experience}")
print(f"Remote preference: {remote_preference}")

print("\n--- DATA TYPES ---")
print(f"first_name: {type(first_name)}")
print(f"years_of_experience: {type(years_of_experience)}")
print(f"remote_preference: {type(remote_preference)}")


# 2. Business Calculations
product_name = "Wireless Headphones"
unit_price = 1250.00
quantity_sold = 85
unit_cost = 780.50

revenue = unit_price * quantity_sold
total_cost = unit_cost * quantity_sold
profit = revenue - total_cost
profit_margin = profit / revenue * 100

print("\n--- SALES AND PROFIT SUMMARY ---")
print(f"Product: {product_name}")
print(f"Revenue: {revenue:,.2f} TRY")
print(f"Total cost: {total_cost:,.2f} TRY")
print(f"Profit: {profit:,.2f} TRY")
print(f"Profit margin: {profit_margin:.1f}%")


# 3. Lists and List Methods
favorite_movies = [
    "The Matrix",
    "Eternal Sunshine of the Spotless Mind",
    "Amélie",
    "High Fidelity",
    "You've Got Mail",
]

print("\n--- MOVIE LIST ---")
print(f"First movie: {favorite_movies[0]}")
print(f"Last movie: {favorite_movies[-1]}")
print(f"Number of movies: {len(favorite_movies)}")

favorite_movies.append("Before Sunrise")
favorite_movies.remove("The Matrix")
favorite_movies.sort()

print("Updated movie list:")
print(favorite_movies)


# 4. Conditional Statements
print("\n--- CANDIDATE EVALUATION ---")

if years_of_experience > 5:
    print("Experienced candidate")
else:
    print("Junior candidate")

if remote_preference:
    print("Remote work preferred")
else:
    print("Office-based work preferred")


# 5. For Loops
print("\n--- FAVORITE MOVIES ---")

for movie in favorite_movies:
    print(f"One of my favorite movies is {movie}.")


# 6. Conditional Logic Inside a Loop
numbers = [12, 18, 25, 9, 40, 31, 7]

print("\n--- VALUE CLASSIFICATION ---")

for number in numbers:
    if number > 20:
        print(f"{number} --> High Value")
    else:
        print(f"{number} --> Low Value")
