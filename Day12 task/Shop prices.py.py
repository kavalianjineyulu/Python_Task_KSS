# Original product prices
prices = [100, 200, 300, 400]

# Apply 10% discount only if price > 200
updated_prices = [price * 0.9 if price > 200 else price for price in prices]

# Print the results
print("Original Prices:", prices)
print("Updated Prices:", updated_prices)
