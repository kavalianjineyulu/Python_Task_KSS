import numpy as np

# Temperatures recorded in a city
temps = np.array([28, 32, 35, 31, 29, 40, 38])

# 1. Identify temperatures greater than 30
result = temps > 30

# 2. Get the indices of those temperatures
indices = np.where(result)[0]

# 3. Print the results
print("Temperatures greater than 30:", temps[result])
print("Indices:", indices)
