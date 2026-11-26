
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student data
marks = np.array([45, 80, 60, 30, 90])
names = ["A", "B", "C", "D", "E"]

# Step 2: Convert into DataFrame
df = pd.DataFrame({
    "Names": names,
    "Marks": marks
})

# Step 3: Display original DataFrame
print("All Students:")
print(df)

# Step 4: Filter students with marks > 50
filtered_df = df[df["Marks"] > 50]

# Step 5: Display filtered DataFrame
print("\nStudents with marks above 50:")
print(filtered_df)

# Step 6: Plot bar chart
plt.bar(filtered_df["Names"], filtered_df["Marks"])

# Step 7: Add labels and title
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.title("Students Scoring Above 50")

# Step 8: Display graph
plt.show()
