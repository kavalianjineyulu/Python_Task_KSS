
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create NumPy array
data = np.array([100, np.nan, 200, 150, np.nan, 300])

# Step 2: Convert into Pandas Series
s = pd.Series(data)

print("Original Series:")
print(s)

# Step 3: Calculate mean
mean_value = s.mean()

print("\nMean:", mean_value)

# Step 4: Replace NaN with mean
cleaned_data = s.fillna(mean_value)

print("\nCleaned Data:")
print(cleaned_data)

# Step 5: Calculate average of cleaned data
average = cleaned_data.mean()

# Step 6: Filter values greater than average
filtered_data = cleaned_data[cleaned_data > average]

print("\nValues greater than average:")
print(filtered_data)

# Step 7: Create figure with two subplots
plt.figure(figsize=(10, 5))

# Line graph of cleaned data
plt.subplot(1, 2, 1)
plt.plot(cleaned_data.index, cleaned_data.values, marker="o")
plt.title("Cleaned Data - Line Graph")
plt.xlabel("Index")
plt.ylabel("Values")
plt.grid(True)

# Bar chart of values greater than average
plt.subplot(1, 2, 2)
plt.bar(filtered_data.index, filtered_data.values)
plt.title("Values Above Average")
plt.xlabel("Index")
plt.ylabel("Values")

# Step 8: Adjust layout
plt.tight_layout()

# Step 9: Display graphs
plt.show()
