# Original nested list
data = [[1, 2, 3], [4, 5], [6]]

# 1. Flatten the nested list using list comprehension
flat_list = [num for sublist in data for num in sublist]

# 2. Find squares of only even numbers
even_squares = [num ** 2 for num in flat_list if num % 2 == 0]

# 3. Print the results
print("Original List:", data)
print("Flattened List:", flat_list)
print("Squares of Even Numbers:", even_squares)
