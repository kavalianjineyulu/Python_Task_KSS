import numpy as np

# Given data
data = np.array([1, 2, 2, 3, 1, 4, 2, 3])

# 1. Find unique numbers and their counts
numbers, counts = np.unique(data, return_counts=True)

# 2. Print numbers with their counts
print("Unique Numbers:", numbers)
print("Counts:", counts)

# 3. Display each number and its count
for num, count in zip(numbers, counts):
    print(num, "appears", count, "times")
