
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create NumPy arrays
salaries = np.array([25000, 30000, 28000, 40000, 50000, 35000])

departments = ["HR", "IT", "HR", "IT", "Sales", "Sales"]

# Step 2: Convert into DataFrame
df = pd.DataFrame({
    "Department": departments,
    "Salary": salaries
})

print("Employee Salary Data:")
print(df)

# Step 3: Line Graph - Salary Trend
plt.figure(figsize=(7, 4))
plt.plot(df.index, df["Salary"], marker='o')
plt.title("Salary Trend")
plt.xlabel("Employee Index")
plt.ylabel("Salary")
plt.grid(True)
plt.show()

# Step 4: Bar Chart - Department-wise Salary Comparison
dept_salary = df.groupby("Department")["Salary"].sum()

plt.figure(figsize=(7, 4))
plt.bar(dept_salary.index, dept_salary.values)
plt.title("Department-wise Salary Comparison")
plt.xlabel("Department")
plt.ylabel("Total Salary")
plt.show()

# Step 5: Pie Chart - Department Distribution
dept_count = df["Department"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(
    dept_count.values,
    labels=dept_count.index,
    autopct="%1.1f%%"
)
plt.title("Department Distribution")
plt.show()

# Step 6: Histogram - Salary Distribution
plt.figure(figsize=(7, 4))
plt.hist(df["Salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# Step 7: Scatter Plot - Index vs Salary
plt.figure(figsize=(7, 4))
plt.scatter(df.index, df["Salary"])
plt.title("Index vs Salary")
plt.xlabel("Employee Index")
plt.ylabel("Salary")
plt.grid(True)
plt.show()
