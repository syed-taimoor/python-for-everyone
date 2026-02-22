# Day 5: Functions
# Topic: Defining Functions, Parameters, Return Values, *args, **kwargs, Lambdas

# ─── Defining and Calling a Function ──────────────────────────────────────────
def greet():
    print("Hello! Welcome to Python.")

greet()

# ─── Parameters and Arguments ──────────────────────────────────────────────────
def greet_user(name):
    print(f"Hello, {name}!")

greet_user("Alice")
greet_user("Bob")

# ─── Default Parameters ────────────────────────────────────────────────────────
def greet_with_message(name, message="Have a great day!"):
    print(f"Hello, {name}! {message}")

greet_with_message("Alice")
greet_with_message("Bob", "How are you?")

# ─── Return Values ─────────────────────────────────────────────────────────────
def add(a, b):
    return a + b

result = add(3, 7)
print("Sum:", result)  # 10

def min_max(numbers):
    return min(numbers), max(numbers)   # return multiple values as a tuple

low, high = min_max([4, 1, 9, 2, 7])
print("Min:", low, "Max:", high)

# ─── *args – Variable Positional Arguments ────────────────────────────────────
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3))           # 6
print(total(10, 20, 30, 40))    # 100

# ─── **kwargs – Variable Keyword Arguments ────────────────────────────────────
def display_info(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

display_info(name="Carol", age=28, city="Tokyo")

# ─── Scope: Local vs Global ────────────────────────────────────────────────────
global_var = "I am global"

def show_scope():
    local_var = "I am local"
    print(global_var)
    print(local_var)

show_scope()
# print(local_var)  # would raise NameError – local_var doesn't exist here

# ─── Lambda (Anonymous) Functions ─────────────────────────────────────────────
square = lambda x: x ** 2
print(square(5))   # 25

multiply = lambda x, y: x * y
print(multiply(3, 4))   # 12

# Lambdas are handy with built-ins like sorted() and filter()
names = ["Charlie", "Alice", "Bob"]
names_sorted = sorted(names, key=lambda n: n.lower())
print(names_sorted)   # ['Alice', 'Bob', 'Charlie']

evens = list(filter(lambda n: n % 2 == 0, range(10)))
print(evens)   # [0, 2, 4, 6, 8]

# ─── Recursive Function ────────────────────────────────────────────────────────
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))   # 120
