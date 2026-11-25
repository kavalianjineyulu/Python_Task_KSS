import pandas as pd
import numpy as np

# Create a Pandas Series
S = pd.Series([10, 50, 30, 80, 20])

# Replace values greater than 40 with 0 using NumPy logic
S = np.where(S > 40, 0, S)

# Convert result back to Pandas Series
S = pd.Series(S)

# Print updated Series
print("Updated Series:")
print(S)
