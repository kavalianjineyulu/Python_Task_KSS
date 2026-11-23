import numpy as np

# Dataset
arr = [-5, 10, 15, -2, 20, 25, 30]

# 1. Convert list into NumPy array
numbers = np.array(arr)

# 2. Filter positive numbers
positive = numbers[numbers > 0]

# 3. Filter even numbers
even = numbers[numbers % 2 == 0]

# 4. Filter numbers that are both positive and even
positive_even = numbers[(numbers > 0) & (numbers % 2 == 0)]

# Print results
print("Original Array:", numbers)
print("Positive Numbers:", positive)
print("Even Numbers:", even)
print("Positive and Even Numbers:", positive_even)
