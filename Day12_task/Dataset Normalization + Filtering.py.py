import numpy as np

# 1. Generate 8 random float values between 0 and 1
arr = np.random.rand(8)

# 2. Normalize by multiplying with 100
normalized = arr * 100

# 3. Filter values greater than 50
filtered = normalized[normalized > 50]

# 4. Sort the filtered values
sorted_values = np.sort(filtered)

# Print results
print("Original Random Values:", arr)
print("Normalized Values:", normalized)
print("Values Greater Than 50:", filtered)
print("Sorted Values:", sorted_values)
