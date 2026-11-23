import numpy as np

# 1. Generate random sales for 10 days (100 to 500)
sales = np.random.randint(100, 501, size=10)

# 2. Print the sales array
print("10 Days Sales:", sales)

# 3. Calculate average sales
average = np.mean(sales)

# 4. Print average
print("Average Sales:", average)
