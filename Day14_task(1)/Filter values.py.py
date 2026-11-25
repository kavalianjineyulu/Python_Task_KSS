import numpy as np
import pandas as pd

# Create NumPy array
arr = np.array([10, 25, 30, 15, 40])

# Convert NumPy array to Pandas Series
S = pd.Series(arr)

# Filter values greater than 20
filtered_values = S[S > 20]

# Print results
print("Pandas Series:")
print(S)

print("Values greater than 20:")
print(filtered_values)
