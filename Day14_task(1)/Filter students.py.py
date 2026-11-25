import numpy as np
import pandas as pd

# Create NumPy arrays
names = np.array(["A", "B", "C"])
marks = np.array([80, 90, 70])

# Create DataFrame
df = pd.DataFrame({
    "Name": names,
    "Marks": marks
})

# Filter students with marks above 75
filtered_students = df[df["Marks"] > 75]

# Print results
print("Student Data:")
print(df)

print("\nStudents with marks above 75:")
print(filtered_students)
