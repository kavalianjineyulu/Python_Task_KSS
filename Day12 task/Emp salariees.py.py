import numpy as np

# Employee salaries
salaries = [25000, 40000, 15000, 50000, 30000]

# 1. Convert list into NumPy array
arr = np.array(salaries)

# 2. Filter salaries above 30000
filtered_salaries = arr[arr > 30000]

# 3. Count employees
count = len(filtered_salaries)

# 4. Print results
print("Employee Salaries:", arr)
print("Salaries Above 30000:", filtered_salaries)
print("Number of Employees:", count)
