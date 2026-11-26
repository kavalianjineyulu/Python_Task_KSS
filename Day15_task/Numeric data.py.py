
import numpy as np
import pandas as pd
import time

# Create a sample file
with open("numbers.txt", "w") as file:
    file.write("10\n20\n30\n40\n50\n60\n")

# Decorator to measure execution time
def calculate_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("\nExecution Time:", end - start, "seconds")

        return result

    return wrapper


# Generator to read numbers line by line
def read_numbers(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.strip()


# Process numeric data
@calculate_time
def process_data(filename):

    numbers = []

    try:
        # Read data using generator
        for value in read_numbers(filename):

            try:
                number = float(value)
                numbers.append(number)

            except ValueError:
                print("Invalid data skipped:", value)

        # Check whether numbers are available
        if len(numbers) == 0:
            print("No valid numeric data found!")
            return

        # Convert list into NumPy array
        arr = np.array(numbers)

        # Calculate mean and standard deviation
        mean_value = np.mean(arr)
        std_value = np.std(arr)

        # Convert results into Pandas DataFrame
        df = pd.DataFrame({
            "Metric": ["Mean", "Standard Deviation"],
            "Value": [mean_value, std_value]
        })

        print("\nNumbers:", arr)
        print("\nStatistical Results:")
        print(df)

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as e:
        print("File error:", e)


# Call the function
process_data("numbers.txt")
