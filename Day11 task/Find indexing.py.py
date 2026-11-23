import numpy as np

# Product defect codes
defect_codes = [2, 4, 1, 4, 3, 4, 5]

# Convert list into NumPy array
arr = np.array(defect_codes)

# Find indexes where value = 4
indexes = np.where(arr == 4)

# Print the result
print("Defect Codes:", arr)
print("Indexes where value = 4:", indexes[0])
