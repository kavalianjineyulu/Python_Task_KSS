
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create sales data
sales = np.array([100, 150, 200, 250, 300])
months = ["Jan", "Feb", "Mar", "Apr", "May"]

# Step 2: Convert data into DataFrame
df = pd.DataFrame({
    "Months": months,
    "Sales": sales
})

# Step 3: Display DataFrame
print(df)

# Step 4: Plot line graph
plt.plot(df["Months"], df["Sales"], marker="o")

# Step 5: Label X-axis and Y-axis
plt.xlabel("Months")
plt.ylabel("Sales")

# Step 6: Add graph title
plt.title("Monthly Sales Report")

# Step 7: Display graph
plt.grid(True)
plt.show()
