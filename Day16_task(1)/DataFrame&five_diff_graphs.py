
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create NumPy arrays
sales = np.array([200, 300, 250, 400, 350])
profit = np.array([50, 70, 60, 90, 80])
products = ["A", "B", "C", "D", "E"]

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Product": products,
    "Sales": sales,
    "Profit": profit
})

print("Product Sales and Profit Data:")
print(df)

# Step 3: Line Graph - Sales Trend
plt.figure(figsize=(7, 4))
plt.plot(products, sales, marker='o')
plt.title("Sales Trend")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# Step 4: Bar Chart - Product vs Sales
plt.figure(figsize=(7, 4))
plt.bar(products, sales)
plt.title("Product vs Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

# Step 5: Pie Chart - Sales Contribution
plt.figure(figsize=(6, 6))
plt.pie(sales, labels=products, autopct="%1.1f%%")
plt.title("Sales Contribution")
plt.show()

# Step 6: Histogram - Profit Distribution
plt.figure(figsize=(7, 4))
plt.hist(profit, bins=5, edgecolor="black")
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.show()

# Step 7: Scatter Plot - Sales vs Profit
plt.figure(figsize=(7, 4))
plt.scatter(sales, profit)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.grid(True)
plt.show()
