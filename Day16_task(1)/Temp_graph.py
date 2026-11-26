
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create NumPy arrays
temps = np.array([28, 30, 32, 35, 33, 31, 29])

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# Step 2: Create DataFrame
df = pd.DataFrame({
    "Day": days,
    "Temperature": temps
})

print("Weekly Temperature Data:")
print(df)

# Step 3: Line Graph - Daily Temperature Trend
plt.figure(figsize=(7, 4))
plt.plot(days, temps, marker='o')
plt.title("Daily Temperature Trend")
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()

# Step 4: Bar Chart - Day-wise Temperature
plt.figure(figsize=(7, 4))
plt.bar(days, temps)
plt.title("Day-wise Temperature")
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.show()

# Step 5: Pie Chart - High vs Low Temperature
high = np.sum(temps > 30)
low = np.sum(temps <= 30)

labels = ["High Temperature", "Low Temperature"]
values = [high, low]

plt.figure(figsize=(6, 6))
plt.pie(values, labels=labels, autopct="%1.1f%%")
plt.title("High vs Low Temperature")
plt.show()

# Step 6: Histogram - Temperature Frequency
plt.figure(figsize=(7, 4))
plt.hist(temps, bins=5, edgecolor="black")
plt.title("Temperature Frequency")
plt.xlabel("Temperature (°C)")
plt.ylabel("Frequency")
plt.show()

# Step 7: Scatter Plot - Day Index vs Temperature
plt.figure(figsize=(7, 4))
plt.scatter(range(len(temps)), temps)
plt.title("Day Index vs Temperature")
plt.xlabel("Day Index")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.show()
