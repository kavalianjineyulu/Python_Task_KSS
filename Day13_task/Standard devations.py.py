import numpy as np

# Given data
values = np.array([10, 12, 15, 18, 100, 14, 13])

# 1. Calculate mean
mean = np.mean(values)

# 2. Calculate standard deviation
std = np.std(values)

# 3. Calculate lower and upper limits
lower_limit = mean - (2 * std)
upper_limit = mean + (2 * std)

# 4. Remove values outside 2 standard deviations
filtered_values = values[
    (values >= lower_limit) & (values <= upper_limit)
]

# 5. Print results
print("Mean:", mean)
print("Standard Deviation:", std)
print("Filtered Values:", filtered_values)
