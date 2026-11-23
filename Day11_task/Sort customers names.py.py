import numpy as np

# Customer names
names = ["Ravi", "Anil", "Sita", "John"]

# 1. Convert list into NumPy array
arr = np.array(names)

# 2. Sort names alphabetically
sorted_names = np.sort(arr)

# 3. Print the results
print("Original Names:", arr)
print("Sorted Names:", sorted_names)
