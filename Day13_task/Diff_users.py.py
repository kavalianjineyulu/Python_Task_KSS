import numpy as np

# Ratings from different users
ratings = np.array([2, 3, 4, 5, 1])

# 1. Find minimum and maximum values
min_value = np.min(ratings)
max_value = np.max(ratings)

# 2. Normalize ratings between 0 and 1
normalized = (ratings - min_value) / (max_value - min_value)

# 3. Print the result
print("Original Ratings:", ratings)
print("Normalized Ratings:", normalized)
