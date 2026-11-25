import numpy as np
import pandas as pd

# Create NumPy array
arr = np.array([10, np.nan, 30, np.nan, 50])

# Convert NumPy array into Pandas Series
S = pd.Series(arr)

# Calculate mean (ignoring NaN values)
mean_value = S.mean()

# Replace NaN values with mean
S = S.fillna(mean_value)

# Print updated Series
print("Updated Series:")
print(S)
