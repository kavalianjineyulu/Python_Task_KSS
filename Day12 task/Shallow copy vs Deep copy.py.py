import copy

# Employee data
employees = [[101, "A"], [102, "B"], [103, "C"]]

# 1. Create a shallow copy
shallow_copy = employees.copy()

# 2. Modify one nested list
employees[0][1] = "Z"

# 3. Print both lists
print("Using Shallow Copy:")
print("Original List:", employees)
print("Shallow Copy:", shallow_copy)

# 4. Create a deep copy
deep_copy = copy.deepcopy(employees)

# 5. Modify the original list again
employees[1][1] = "X"

# 6. Print original and deep copy
print("\nUsing Deep Copy:")
print("Original List:", employees)
print("Deep Copy:", deep_copy)
