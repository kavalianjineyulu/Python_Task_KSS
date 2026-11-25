import numpy as np
import pandas as pd

# Create NumPy array
arr = np.array([
    [100, 200],
    [150, 250],
    [80, 120],
    [300, 400]
])

# Convert NumPy array into DataFrame
df = pd.DataFrame(arr, columns=["Sales", "Profit"])

# Filter rows where Sales > 100
filtered_data = df[df["Sales"] > 100]

# Calculate average Profit
avg_profit = filtered_data["Profit"].mean()

# Print results
print("Original DataFrame:")
print(df)

print("\nFiltered Data:")
print(filtered_data)

print("\nAverage Profit:", avg_profit)
