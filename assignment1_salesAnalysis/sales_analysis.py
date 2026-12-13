from pathlib import Path

# Simulated daily sales data
shop_name = "Campus Coffee Shop"
drinks_sold = 120
price_per_drink = 4.50
pastries_sold = 45
price_per_pastry = 3.00

# Calculate revenue
drink_revenue = drinks_sold * price_per_drink
pastry_revenue = pastries_sold * price_per_pastry
total_revenue = drink_revenue + pastry_revenue
print(f"Shop: {shop_name}")
print(f"Drink revenue: ${drink_revenue:.2f}")
print(f"Pastry revenue: ${pastry_revenue:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

# Print the report
report_path = Path(__file__).with_name("sales_report.txt")
print("\n--- Sales Report ---")
print(report_path.read_text(encoding="utf-8"))

# Evaluate the daily revenue target
if total_revenue >= 500:
    print("The shop has reached the $500 revenue target.")
else:
    print("The shop has not reached the $500 revenue target.")

# Recommendation 1: prioritize drink availability
print("\n--- Recommendation 1 ---")
print(f"Drink revenue share: {drink_revenue / total_revenue * 100:.2f}%")
print(f"Pastry revenue share: {pastry_revenue / total_revenue * 100:.2f}%")

# Recommendation 2: sell 15 additional pastries
additional_revenue = 15 * price_per_pastry
print("\n--- Recommendation 2 ---")
print(f"Additional revenue: ${additional_revenue:.2f}")
print(f"Projected total: ${total_revenue + additional_revenue:.2f}")

# Recommendation 3: test a price increase, holding quantity constant
new_drink_price = 4.75
projected_revenue = drinks_sold * new_drink_price + pastry_revenue
print("\n--- Recommendation 3 ---")
print(f"Projected total: ${projected_revenue:.2f}")
print(f"Revenue increase: ${projected_revenue - total_revenue:.2f}")
