import numpy as np

# Product prices
prices = [10.5, 20.8, 15.3]

# Convert list into NumPy array
arr = np.array(prices)

# Convert float array into integer array
int_arr = arr.astype(int)

# Print the results
print("Original Array:", arr)
print("Integer Array:", int_arr)
print("Data Type:", int_arr.dtype)
