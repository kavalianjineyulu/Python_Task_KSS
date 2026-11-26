
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student data
marks = np.array([45, 67, 89, 56, 72, 91, 38])
students = ["A", "B", "C", "D", "E", "F", "G"]

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Students": students,
    "Marks": marks
})

# Step 3: Display DataFrame
print("Student Marks:")
print(df)

# Step 4: Categorize Pass and Fail
status = np.where(df["Marks"] > 50, "Pass", "Fail")

# Step 5: Count Pass and Fail
counts = pd.Series(status).value_counts()

print("\nPass and Fail Count:")
print(counts)

# Step 6: Create figure with 5 subplots
plt.figure(figsize=(15, 10))

# Graph 1: Line Graph
plt.subplot(2, 3, 1)
plt.plot(df["Students"], df["Marks"], marker="o")
plt.title("Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.grid(True)

# Graph 2: Bar Chart
plt.subplot(2, 3, 2)
plt.bar(df["Students"], df["Marks"])
plt.title("Student vs Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

# Graph 3: Pie Chart
plt.subplot(2, 3, 3)
plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Pass vs Fail")

# Graph 4: Histogram
plt.subplot(2, 3, 4)
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

# Graph 5: Scatter Plot
plt.subplot(2, 3, 5)
plt.scatter(df.index, df["Marks"])
plt.title("Index vs Marks")
plt.xlabel("Index")
plt.ylabel("Marks")
plt.grid(True)

# Step 7: Adjust layout
plt.tight_layout()

# Step 8: Display all graphs
plt.show()
