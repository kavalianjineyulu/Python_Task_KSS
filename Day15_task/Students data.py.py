
import numpy as np
import pandas as pd
import math

try:
    # Generate student marks using NumPy
    marks = np.random.randint(0, 101, 5)

    # Student names
    names = ["Rahul", "Amit", "Priya", "Sneha", "Arjun"]

    # Convert into Pandas DataFrame
    df = pd.DataFrame({
        "Name": names,
        "Marks": marks
    })

    print("Student Marks:")
    print(df)

    # Use condition to filter passing students
    passed = df[df["Marks"] >= 40]

    print("\nPassing Students:")
    print(passed)

    # Calculate mean using NumPy
    average = np.mean(marks)

    print("\nAverage Marks:", average)

    # Calculate mean using math module
    average_math = math.fsum(marks) / len(marks)

    print("Mean using math:", average_math)

    # Use loop to print results
    print("\nStudent Results:")

    for index, row in df.iterrows():
        if row["Marks"] >= 40:
            result = "Pass"
        else:
            result = "Fail"

        print(row["Name"], "-", row["Marks"], "-", result)

except Exception as e:
    print("Error:", e)
