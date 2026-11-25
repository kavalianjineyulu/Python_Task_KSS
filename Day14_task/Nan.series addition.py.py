import pandas as pd

# Create two Series
S1 = pd.Series([10, 20, 30], index=["a", "b", "c"])
S2 = pd.Series([5, 15, 25], index=["b", "c", "d"])

# 1. Add both Series
result = S1 + S2

print("Addition of Two Series:")
print(result)

# 2. Replace NaN with 0
final_result = result.fillna(0)

print("\nFinal Result after Replacing NaN with 0:")
print(final_result)

# 3. Calculate total
print("\nTotal Sum:", final_result.sum())
