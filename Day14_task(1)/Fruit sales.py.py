import pandas as pd

# Create first Series
S1 = pd.Series([10, 20, 30], index=["apple", "banana", "cherry"])

# Create second Series
S2 = pd.Series([5, 15, 25], index=["apple", "banana", "cherry"])

# Add both Series
total_sales = S1 + S2

# Find total sales of all fruits
grand_total = total_sales.sum()

# Print results
print("Total Sales of Each Fruit:")
print(total_sales)

print("\nTotal Sales of All Fruits:", grand_total)
