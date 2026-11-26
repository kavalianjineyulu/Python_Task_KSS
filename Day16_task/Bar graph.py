
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student data
names = ["A", "B", "C", "D"]
marks = np.array([70, 85, 60, 90])

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Names": names,
    "Marks": marks
})

# Step 3: Display DataFrame
print(df)

# Step 4: Plot bar graph
plt.bar(df["Names"], df["Marks"])

# Step 5: Label X-axis and Y-axis
plt.xlabel("Student Names")
plt.ylabel("Marks")

# Step 6: Add title
plt.title("Student Marks Report")

# Step 7: Display graph
plt.show()
