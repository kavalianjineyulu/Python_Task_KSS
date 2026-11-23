import numpy as np

# Monthly sales data
sales = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]

# 1. Convert list into NumPy array
arr = np.array(sales)

# 2. Reshape into 4 rows and 3 columns
matrix = arr.reshape(4, 3)

# Print the results
print("Original Array:", arr)
print("4 x 3 Sales Matrix:")
print(matrix)
