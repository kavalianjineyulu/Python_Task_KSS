
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create monthly expenses
expenses = np.array([500, 300, 200])
labels = ["Food", "Rent", "Travel"]

# Step 2: Create pie chart
plt.pie(
    expenses,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

# Step 3: Add title
plt.title("Monthly Expenses Distribution")

# Step 4: Display pie chart
plt.show()
