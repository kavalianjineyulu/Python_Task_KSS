import numpy as np

# Roll numbers
roll_numbers = [101, 102, 103, 104, 105, 106]

# Convert list into NumPy array
arr = np.array(roll_numbers)

# Extract middle students (index 2 to 4)
middle_students = arr[2:5]

# Print the result
print("Middle Students:", middle_students)
