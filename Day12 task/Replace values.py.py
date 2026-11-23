import numpy as np

# Original dataset
data = [5, 12, 18, 7, 25, 30]

# 1. Convert list into NumPy array
arr = np.array(data)

# 2. Replace values greater than 15 with 0
arr[arr > 15] = 0

# 3. Print the updated array
print("Updated Array:", arr)
