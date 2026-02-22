# Day 1: Python Basics
# Topic: Hello World, Variables, and Data Types

# ─── Hello World ───────────────────────────────────────────────────────────────
print("Hello, World!")
print("Welcome to Python for Everyone!")

# ─── Variables ─────────────────────────────────────────────────────────────────
# Variables store data. You don't need to declare a type in Python.
name = "Alice"
age = 25
height = 5.6
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

# ─── Data Types ────────────────────────────────────────────────────────────────
# int   – whole numbers
count = 10
print(type(count))       # <class 'int'>

# float – decimal numbers
price = 19.99
print(type(price))       # <class 'float'>

# str   – text (string)
greeting = "Hello"
print(type(greeting))    # <class 'str'>

# bool  – True or False
is_active = False
print(type(is_active))   # <class 'bool'>

# NoneType – represents "no value"
nothing = None
print(type(nothing))     # <class 'NoneType'>

# ─── Type Conversion ───────────────────────────────────────────────────────────
num_str = "42"
num_int = int(num_str)     # string → int
num_float = float(num_str) # string → float
back_to_str = str(num_int) # int    → string

print(num_int, type(num_int))
print(num_float, type(num_float))
print(back_to_str, type(back_to_str))

# ─── Getting User Input ────────────────────────────────────────────────────────
# Uncomment the lines below to try interactive input:
# user_name = input("Enter your name: ")
# print("Hello,", user_name)
