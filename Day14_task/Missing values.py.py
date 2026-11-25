import pandas as pd

# Original dictionary
cities = {
    "Delhi": 2000000,
    "Mumbai": 3000000,
    "Chennai": 1500000
}

# Required city index
city_names = ["Delhi", "Chennai", "Bangalore"]

# Create a Pandas Series
s = pd.Series(cities, index=city_names)

# Display the Series
print("City Population:")
print(s)

# Identify missing values
print("\nMissing Values:")
print(s.isna())

# Display cities with missing values
print("\nCities with NaN values:")
print(s[s.isna()])
