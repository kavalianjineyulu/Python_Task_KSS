
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create scores
scores = np.array([40, 60, 80, 30, 90])

# Step 2: Categorize Pass and Fail
status = np.where(scores > 50, "Pass", "Fail")

# Step 3: Create DataFrame
df = pd.DataFrame({
    "Scores": scores,
    "Status": status
})

# Step 4: Display DataFrame
print("Student Results:")
print(df)

# Step 5: Count Pass and Fail using Pandas
counts = df["Status"].value_counts()

print("\nPass and Fail Count:")
print(counts)

# Step 6: Plot Pie Chart
plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    startangle=90
)

# Step 7: Add title
plt.title("Pass vs Fail Results")

# Step 8: Display chart
plt.show()
