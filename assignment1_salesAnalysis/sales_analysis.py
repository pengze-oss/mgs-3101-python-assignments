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
