import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Marks": [50, 80, 30, 90]
})

# 1. Create Status column
df["Status"] = df["Marks"].apply(
    lambda x: "Fail" if x < 50 else "Pass"
)

# 2. Filter only passed students
passed_students = df[df["Status"] == "Pass"]

# 3. Calculate average marks of passed students
average_marks = passed_students["Marks"].mean()

# Print results
print("Student Results:")
print(df)

print("\nPassed Students:")
print(passed_students)

print("\nAverage Marks of Passed Students:", average_marks)
