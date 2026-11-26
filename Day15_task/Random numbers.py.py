
import random

# 1. Generate 10 random numbers
numbers = []

for i in range(10):
    num = random.randint(1, 100)
    numbers.append(num)

print("Random Numbers:")
print(numbers)

# 2. Count even and odd numbers using loop and condition
even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("\nEven Numbers Count:", even_count)
print("Odd Numbers Count:", odd_count)

# 3. Remove duplicates using set
unique_numbers = set(numbers)

print("\nNumbers after removing duplicates:")
print(unique_numbers)
