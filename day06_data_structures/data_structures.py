# Day 6: Data Structures
# Topic: Lists, Tuples, Dictionaries, and Sets

# ═══════════════════════════════════════════════════════════════════════════════
# LISTS – ordered, mutable, allows duplicates
# ═══════════════════════════════════════════════════════════════════════════════
fruits = ["apple", "banana", "cherry", "apple"]

# Accessing elements
print(fruits[0])    # apple
print(fruits[-1])   # apple (last element)

# Slicing
print(fruits[1:3])  # ['banana', 'cherry']

# Modifying
fruits.append("mango")          # add to end
fruits.insert(1, "blueberry")   # insert at index
fruits.remove("apple")          # remove first occurrence
popped = fruits.pop()           # remove and return last element
print(fruits)

# Useful list methods
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()
print("Sorted:", numbers)
print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Max:", max(numbers))

# List comprehension
squares = [x ** 2 for x in range(1, 6)]
print("Squares:", squares)   # [1, 4, 9, 16, 25]

even_squares = [x ** 2 for x in range(1, 11) if x % 2 == 0]
print("Even squares:", even_squares)   # [4, 16, 36, 64, 100]

# ═══════════════════════════════════════════════════════════════════════════════
# TUPLES – ordered, immutable, allows duplicates
# ═══════════════════════════════════════════════════════════════════════════════
coordinates = (10.5, 20.3)
rgb = (255, 128, 0)

print(coordinates[0])   # 10.5

# Unpacking
x, y = coordinates
print(f"x={x}, y={y}")

# Single-element tuple needs a trailing comma
single = (42,)
print(type(single))   # <class 'tuple'>

# ═══════════════════════════════════════════════════════════════════════════════
# DICTIONARIES – key-value pairs, ordered (Python 3.7+), mutable
# ═══════════════════════════════════════════════════════════════════════════════
student = {
    "name": "Alice",
    "age": 22,
    "grades": [90, 85, 92]
}

# Accessing values
print(student["name"])
print(student.get("age"))
print(student.get("email", "N/A"))   # default if key missing

# Modifying
student["email"] = "alice@example.com"
student["age"] = 23

# Iterating
for key, value in student.items():
    print(f"  {key}: {value}")

# Dictionary comprehension
word = "hello"
char_count = {ch: word.count(ch) for ch in set(word)}
print("Char count:", char_count)

# ═══════════════════════════════════════════════════════════════════════════════
# SETS – unordered, unique elements, mutable
# ═══════════════════════════════════════════════════════════════════════════════
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Union:       ", set_a | set_b)
print("Intersection:", set_a & set_b)
print("Difference:  ", set_a - set_b)
print("Symmetric:   ", set_a ^ set_b)

# Removing duplicates from a list
nums_with_dups = [1, 2, 2, 3, 4, 4, 5]
unique = list(set(nums_with_dups))
unique.sort()
print("Unique:", unique)
