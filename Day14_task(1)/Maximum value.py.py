import numpy as np
import pandas as pd

# Create NumPy array
arr = np.array([12, 45, 22, 67, 34])

# Convert NumPy array into Pandas Series
S = pd.Series(arr)

# Find maximum value
max_value = S.max()

# Print results
print("Pandas Series:")
print(S)

print("Maximum value:", max_value)
