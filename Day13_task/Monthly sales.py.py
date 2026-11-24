import numpy as np

# Monthly sales
sales = np.array([12000, 18000, 9000, 22000, 15000, 30000])

# 1. Calculate average sales
average = np.mean(sales)

# 2. Filter sales greater than average
filtered_sales = sales[sales > average]

# 3. Print the results
print("Average Sales:", average)
print("Sales greater than average:", filtered_sales)
