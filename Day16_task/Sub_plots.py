
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create sales data
sales = np.array([100, 200, 150, 300])
products = ["A", "B", "C", "D"]

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Products": products,
    "Sales": sales
})

# Step 3: Display DataFrame
print("Product Sales Data:")
print(df)

# Step 4: Create single figure with 3 subplots
plt.figure(figsize=(12, 5))

# Subplot 1: Line Graph
plt.subplot(1, 3, 1)
plt.plot(df["Products"], df["Sales"], marker="o")
plt.title("Sales Trend")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.grid(True)

# Subplot 2: Bar Chart
plt.subplot(1, 3, 2)
plt.bar(df["Products"], df["Sales"])
plt.title("Sales Comparison")
plt.xlabel("Products")
plt.ylabel("Sales")

# Subplot 3: Pie Chart
plt.subplot(1, 3, 3)
plt.pie(
    df["Sales"],
    labels=df["Products"],
    autopct="%1.1f%%"
)
plt.title("Sales Distribution")

# Step 5: Adjust layout
plt.tight_layout()

# Step 6: Display all graphs
plt.show()
