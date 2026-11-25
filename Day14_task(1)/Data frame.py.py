import numpy as np
import pandas as pd

# Create NumPy array
data = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

# Convert NumPy array into DataFrame
df = pd.DataFrame(data, columns=["X", "Y"])

# Print DataFrame
print("Pandas DataFrame:")
print(df)
