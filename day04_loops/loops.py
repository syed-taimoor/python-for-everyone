# Day 4: Loops
# Topic: for loops, while loops, break, continue, and range()

# ─── for Loop ──────────────────────────────────────────────────────────────────
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print("Fruit:", fruit)

# ─── range() ───────────────────────────────────────────────────────────────────
# range(stop)
for i in range(5):
    print(i, end=" ")   # 0 1 2 3 4
print()

# range(start, stop)
for i in range(2, 7):
    print(i, end=" ")   # 2 3 4 5 6
print()

# range(start, stop, step)
for i in range(0, 20, 5):
    print(i, end=" ")   # 0 5 10 15
print()

# ─── while Loop ────────────────────────────────────────────────────────────────
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# ─── break – exit the loop early ───────────────────────────────────────────────
for num in range(10):
    if num == 5:
        print("Found 5, stopping.")
        break
    print(num, end=" ")
print()

# ─── continue – skip the current iteration ────────────────────────────────────
for num in range(10):
    if num % 2 == 0:
        continue     # skip even numbers
    print(num, end=" ")   # 1 3 5 7 9
print()

# ─── else Clause on a Loop ─────────────────────────────────────────────────────
# The else block runs when the loop finishes without hitting break.
for num in range(3):
    print(num)
else:
    print("Loop finished normally.")

# ─── Nested Loops ──────────────────────────────────────────────────────────────
for row in range(1, 4):
    for col in range(1, 4):
        print(f"{row * col:3}", end="")
    print()   # multiplication table (3x3)

# ─── enumerate() – loop with index ────────────────────────────────────────────
colors = ["red", "green", "blue"]
for index, color in enumerate(colors, start=1):
    print(f"{index}. {color}")

# ─── Iterating Over a Dictionary ───────────────────────────────────────────────
person = {"name": "Bob", "age": 30, "city": "Paris"}
for key, value in person.items():
    print(f"{key}: {value}")
