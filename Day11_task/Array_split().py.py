import numpy as np

# Dataset
data = [50, 60, 70, 80, 90, 100, 110, 120]

# 1. Convert list into NumPy array
arr = np.array(data)

# 2. Split array into 4 equal parts
parts = np.array_split(arr, 4)

# 3. Print the results
print("Original Array:", arr)
print("Data Split Among 4 Servers:")

for i, part in enumerate(parts):
    print("Server", i + 1, ":", part)
