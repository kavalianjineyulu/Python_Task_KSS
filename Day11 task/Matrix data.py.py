import numpy as np

# Student marks in two subjects
marks = [
    [78, 85],
    [90, 88],
    [67, 72]
]

# 1. Convert list into NumPy array
arr = np.array(marks)

# 2. Access second student's second subject mark
print("Second Student's Second Subject Mark:", arr[1, 1])
