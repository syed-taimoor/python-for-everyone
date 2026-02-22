# Day 3: Control Flow
# Topic: if, elif, else, and Nested Conditions

# ─── Basic if / else ───────────────────────────────────────────────────────────
temperature = 30

if temperature > 25:
    print("It's hot outside.")
else:
    print("It's cool outside.")

# ─── if / elif / else ──────────────────────────────────────────────────────────
score = 72

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)  # C

# ─── Nested Conditions ─────────────────────────────────────────────────────────
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed.")
    else:
        print("Please bring your ID.")
else:
    print("You must be 18 or older to enter.")

# ─── Combining Conditions ──────────────────────────────────────────────────────
username = "admin"
password = "secret123"

if username == "admin" and password == "secret123":
    print("Login successful!")
else:
    print("Invalid credentials.")

# ─── Ternary Expression (one-liner if/else) ────────────────────────────────────
number = 7
result = "odd" if number % 2 != 0 else "even"
print(number, "is", result)   # 7 is odd

# ─── Checking Membership ───────────────────────────────────────────────────────
fruits = ["apple", "banana", "cherry"]
item = "banana"

if item in fruits:
    print(item, "is in the list.")
else:
    print(item, "is not in the list.")
