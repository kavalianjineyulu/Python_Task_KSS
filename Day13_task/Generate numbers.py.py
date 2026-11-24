import numpy as np

# 1. Generate 10 random numbers between 1 and 99
nums = np.random.randint(1, 100, 10)

# 2. Filter numbers divisible by 5
filtered = nums[nums % 5 == 0]

# 3. Sort the filtered numbers
sorted_result = np.sort(filtered)

# 4. Print results
print("Random Numbers:", nums)
print("Numbers divisible by 5:", filtered)
print("Sorted Result:", sorted_result)
