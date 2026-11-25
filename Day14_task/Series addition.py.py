import pandas as pd
# Create two Series
S1 = pd.Series([10, 20, 30], index=["apple", "banana", "cherry"])

S2 = pd.Series([5, 15, 25], index=["apple", "banana", "cherry"])

# 1. Add both Series
total_sales = S1 + S2

# 2. Calculate total sales of all fruits
grand_total = total_sales.sum()

# Display results
print("Total sales of each fruit:")
print(total_sales)

print("\nTotal sales of all fruits:", grand_total)
