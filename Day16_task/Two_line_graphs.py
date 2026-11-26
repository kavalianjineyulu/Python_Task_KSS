
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create data
data = {
    "Month": ["Jan", "Feb", "Mar"],
    "Store_A": [100, 150, 200],
    "Store_B": [90, 140, 210]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Display DataFrame
print(df)

# Step 4: Plot two line graphs
plt.plot(df["Month"], df["Store_A"], marker="o", label="Store A")
plt.plot(df["Month"], df["Store_B"], marker="o", label="Store B")

# Step 5: Add labels and title
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Comparison")

# Step 6: Add legend
plt.legend()

# Step 7: Display grid
plt.grid(True)

# Step 8: Display graph
plt.show()
