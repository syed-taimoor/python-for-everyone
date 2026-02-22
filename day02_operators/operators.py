# Day 2: Operators and Expressions
# Topic: Arithmetic, Comparison, Logical, and Assignment Operators

# ─── Arithmetic Operators ──────────────────────────────────────────────────────
a = 10
b = 3

print("Addition:      ", a + b)   # 13
print("Subtraction:   ", a - b)   # 7
print("Multiplication:", a * b)   # 30
print("Division:      ", a / b)   # 3.333...
print("Floor Division:", a // b)  # 3
print("Modulus:       ", a % b)   # 1
print("Exponentiation:", a ** b)  # 1000

# ─── Comparison Operators ──────────────────────────────────────────────────────
x = 5
y = 10

print(x == y)   # False – equal
print(x != y)   # True  – not equal
print(x > y)    # False – greater than
print(x < y)    # True  – less than
print(x >= y)   # False – greater than or equal
print(x <= y)   # True  – less than or equal

# ─── Logical Operators ─────────────────────────────────────────────────────────
p = True
q = False

print(p and q)  # False – both must be True
print(p or q)   # True  – at least one must be True
print(not p)    # False – negation

# ─── Assignment Operators ──────────────────────────────────────────────────────
n = 10
n += 5   # n = n + 5  → 15
n -= 3   # n = n - 3  → 12
n *= 2   # n = n * 2  → 24
n //= 4  # n = n // 4 → 6
n **= 2  # n = n ** 2 → 36
print("n after assignments:", n)  # 36

# ─── String Operators ──────────────────────────────────────────────────────────
first = "Hello"
second = " World"

combined = first + second          # concatenation
repeated = first * 3               # repetition

print(combined)   # Hello World
print(repeated)   # HelloHelloHello

# ─── Operator Precedence (PEMDAS / BODMAS) ────────────────────────────────────
result = 2 + 3 * 4 ** 2 - 1   # 4**2=16, 3*16=48, 2+48=50, 50-1=49
print("Result:", result)       # 49
