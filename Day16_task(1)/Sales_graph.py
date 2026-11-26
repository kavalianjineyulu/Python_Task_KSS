
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create sales data
sales = np.array([100, 150, 200, 180, 220, 300])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Months": months,
    "Sales": sales
})

# Step 3: Display DataFrame
print("Monthly Sales Data:")
print(df)

# Step 4: Create figure with 5 subplots
plt.figure(figsize=(15, 10))

# Graph 1: Line Graph - Sales Trend
plt.subplot(2, 3, 1)
plt.plot(df["Months"], df["Sales"], marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)

# Graph 2: Bar Chart - Month-wise Comparison
plt.subplot(2, 3, 2)
plt.bar(df["Months"], df["Sales"])
plt.title("Month-wise Sales Comparison")
plt.xlabel("Months")
plt.ylabel("Sales")

# Graph 3: Pie Chart - Monthly Contribution
plt.subplot(2, 3, 3)
plt.pie(
    df["Sales"],
    labels=df["Months"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Monthly Sales Contribution")

# Graph 4: Histogram - Sales Frequency
plt.subplot(2, 3, 4)
plt.hist(df["Sales"], bins=5, edgecolor="black")
plt.title("Sales Frequency Distribution")
plt.xlabel("Sales Values")
plt.ylabel("Frequency")

# Graph 5: Scatter Plot - Index vs Sales
plt.subplot(2, 3, 5)
plt.scatter(df.index, df["Sales"])
plt.title("Month Index vs Sales")
plt.xlabel("Month Index")
plt.ylabel("Sales")
plt.grid(True)

# Step 5: Adjust layout
plt.tight_layout()

# Step 6: Display all graphs
plt.show()
