
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create product data
products = ["Pen", "Book", "Pencil"]
sales = np.array([50, 80, 40])

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Products": products,
    "Sales": sales
})

# Step 3: Display DataFrame
print(df)

# Step 4: Plot bar chart
plt.bar(df["Products"], df["Sales"])

# Step 5: Add labels
plt.xlabel("Products")
plt.ylabel("Sales")

# Step 6: Add title
plt.title("Product Sales Report")

# Step 7: Display chart
plt.show()
