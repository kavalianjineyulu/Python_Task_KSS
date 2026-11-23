import numpy as np

# Weather station temperature data
temperatures = [28, 31, 35, 27, 40, 22]

# 1. Convert list into NumPy array
arr = np.array(temperatures)

# 2. Filter temperatures greater than 30
filtered = arr[arr > 30]

# 3. Print the result
print("Original Temperatures:", arr)
print("Temperatures Above 30°C:", filtered)
