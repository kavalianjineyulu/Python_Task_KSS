import numpy as np

# Original dataset
arr = np.array([10, 20, 30, 40])

# 1. Create a copy of the array
copy_arr = arr.copy()

# 2. Modify the original array
arr[0] = 100

# 3. Print original and copied arrays
print("Using copy():")
print("Original Array:", arr)
print("Copied Array:", copy_arr)

# 4. Create a view of the array
view_arr = arr.view()

# 5. Modify the original array
arr[1] = 200

# 6. Print original and view arrays
print("\nUsing view():")
print("Original Array:", arr)
print("View Array:", view_arr)
