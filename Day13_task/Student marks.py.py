import numpy as np

# Marks of 5 students in 3 subjects
marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [50, 65, 70],
    [90, 95, 85],
    [40, 55, 60]
])

# 1. Calculate total marks of each student
total_marks = np.sum(marks, axis=1)

# 2. Calculate class average
class_average = np.mean(total_marks)

# 3. Identify students above class average
above_average = total_marks[total_marks > class_average]

# Display results
print("Total marks of each student:", total_marks)
print("Class average:", class_average)
print("Students above class average:", above_average)
