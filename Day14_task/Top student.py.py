import pandas as pd

# Create DataFrame
data = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Math": [80, 70, 60],
    "Science": [90, 60, 70]
})

# 1. Add Total column
data["Total"] = data["Math"] + data["Science"]

# 2. Find student with highest total marks
top_student = data.loc[data["Total"].idxmax()]

# Print results
print("Student Marks:")
print(data)

print("\nStudent with Highest Total Marks:")
print(top_student)
