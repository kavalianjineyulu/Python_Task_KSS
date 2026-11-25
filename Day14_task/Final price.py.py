import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    "Price": [100, 200, 300]
})

# 1. Calculate 10% Discount
df["Discount"] = df["Price"] * 0.10

# 2. Calculate Final Price
df["Final Price"] = df["Price"] - df["Discount"]

# Print DataFrame
print(df)
