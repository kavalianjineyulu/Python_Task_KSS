
import math

# 1. Student names and marks stored in a list of tuples
students = [
    ("Rahul", 85),
    ("Amit", 45),
    ("Priya", 78),
    ("Sneha", 95),
    ("John", 35)
]

# 2. Convert list of tuples into dictionary
student_dict = dict(students)

print("Student Dictionary:")
print(student_dict)

# 3. Find students scoring above 50 using loop and condition
passed_students = []

for name, marks in student_dict.items():
    if marks > 50:
        passed_students.append((name, marks))

print("\nStudents scoring above 50:")

for name, marks in passed_students:
    print(name, ":", marks)

# 4. Calculate average marks using math module
total_marks = sum(student_dict.values())
average = math.floor(total_marks / len(student_dict))

print("\nAverage Marks:", average)

# 5. Store results in a text file
with open("student_results.txt", "w") as file:

    file.write("Student Results\n")
    file.write("--------------------\n")

    file.write("Students scoring above 50:\n")

    for name, marks in passed_students:
        file.write(f"{name}: {marks}\n")

    file.write(f"\nAverage Marks: {average}")

print("\nResults successfully saved to student_results.txt")
