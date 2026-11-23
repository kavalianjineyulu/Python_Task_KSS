import copy

# Original classroom data
classes = [["Math", [30, 35]], ["Science", [25, 28]]]

# 1. Create a deep copy
copied_classes = copy.deepcopy(classes)

# 2. Modify student count in original list
classes[0][1][0] = 50

# 3. Print both lists
print("Original Classes:", classes)
print("Copied Classes:", copied_classes)
