import pandas as pd

# Create a Series
S = pd.Series([100, 200, 300, 400], index=["A", "B", "C", "D"])

# Access values for B and D
subset = S[["B", "D"]]

# Print the subset
print(subset)
