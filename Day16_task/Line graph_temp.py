
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create temperature data
temps = np.array([28, 30, 32, 31, 29])

# Step 2: Convert NumPy array into Pandas Series
s = pd.Series(temps)

# Step 3: Display Series
print(s)

# Step 4: Plot line graph
plt.plot(s, marker="o")

# Step 5: Add title and labels
plt.title("Daily Temperature Report")
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")

# Step 6: Add grid
plt.grid(True)

# Step 7: Display graph
plt.show()
