import numpy as np

# 1. Generate a 3x3 matrix of random numbers (0 to 50)
arr = np.random.randint(0, 51, size=(3, 3))

# 2. Filter elements greater than 25
filtered = arr[arr > 25]

# 3. Print the results
print("Original Matrix:")
print(arr)

print("Values Greater Than 25:")
print(filtered)
