import numpy as np

# Create a dataset
data = np.arange(1, 13)

# 1. Reshape into a 3x4 matrix
matrix = data.reshape(3, 4)

# 2. Calculate average of each row
row_average = np.mean(matrix, axis=1)

# 3. Print the results
print("3x4 Matrix:")
print(matrix)

print("Average of each row:", row_average)
