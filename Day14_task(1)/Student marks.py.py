import numpy as np
import pandas as pd

# Create NumPy array
arr = np.array([
    [80, 90],
    [70, 60],
    [85, 95]
])

# Convert NumPy array into DataFrame
df = pd.DataFrame(arr, columns=["Math", "Science"])

# Add Total column
df["Total"] = df["Math"] + df["Science"]

# Find student with highest total
highest_student = df["Total"].idxmax()

# Print DataFrame
print("Student Marks:")
print(df)

print("\nStudent with Highest Total:")
print("Student", highest_student + 1)
print("Highest Total:", df.loc[highest_student, "Total"])
