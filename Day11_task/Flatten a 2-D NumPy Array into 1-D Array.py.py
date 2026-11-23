import numpy as np

# Image stored as a 2 x 3 matrix
image = [
    [1, 2, 3],
    [4, 5, 6]
]

# 1. Convert list into NumPy array
arr = np.array(image)

# 2. Flatten the 2-D array into 1-D
flat_arr = arr.flatten()

# 3. Print the results
print("Original 2-D Array:")
print(arr)

print("Flattened 1-D Array:")
print(flat_arr)
