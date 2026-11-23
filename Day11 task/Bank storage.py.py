import numpy as np

# Original transaction amounts
transactions = [1200, 500, 800, 1500]

# 1. Convert list into NumPy array
arr = np.array(transactions)

# 2. Print the type of the object
print("Type of object:", type(arr))

# 3. Verify whether it is a NumPy ndarray
print("Is NumPy ndarray:", isinstance(arr, np.ndarray))
