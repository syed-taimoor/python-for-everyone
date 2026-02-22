# Day 7: String Manipulation
# Topic: String Methods, Formatting, and Common Operations

# ─── Creating Strings ──────────────────────────────────────────────────────────
single = 'Hello'
double = "World"
multi_line = """This is
a multi-line
string."""

print(single, double)
print(multi_line)

# ─── String Indexing and Slicing ───────────────────────────────────────────────
text = "Python"
print(text[0])      # P
print(text[-1])     # n
print(text[1:4])    # yth
print(text[::-1])   # nohtyP  (reversed)

# ─── Common String Methods ─────────────────────────────────────────────────────
sentence = "  Hello, Python World!  "

print(sentence.strip())          # remove leading/trailing whitespace
print(sentence.lower())          # all lowercase
print(sentence.upper())          # all uppercase
print(sentence.title())          # title case
print(sentence.replace("Python", "Everyone"))
print(sentence.strip().split(", "))   # split by delimiter → list

# ─── Checking String Content ───────────────────────────────────────────────────
print("hello".isalpha())     # True  – letters only
print("123".isdigit())       # True  – digits only
print("abc123".isalnum())    # True  – letters and digits
print("  ".isspace())        # True  – whitespace only
print("Hello".startswith("He"))  # True
print("Hello".endswith("lo"))    # True
print("world" in "Hello world")  # True

# ─── Finding and Counting ──────────────────────────────────────────────────────
msg = "banana"
print(msg.count("a"))           # 3
print(msg.find("n"))            # 2  (first occurrence)
print(msg.index("n"))           # 2  (raises ValueError if not found)

# ─── String Formatting ─────────────────────────────────────────────────────────
name = "Alice"
age = 25

# f-strings (Python 3.6+) – preferred
print(f"My name is {name} and I am {age} years old.")

# format() method
print("My name is {} and I am {} years old.".format(name, age))

# Numeric formatting
pi = 3.14159265
print(f"Pi to 2 decimal places: {pi:.2f}")
print(f"Pi in scientific notation: {pi:.2e}")
print(f"Left-padded number: {42:>10}")
print(f"Zero-padded number: {42:010}")

# ─── Joining and Splitting ─────────────────────────────────────────────────────
words = ["Python", "is", "awesome"]
joined = " ".join(words)
print(joined)   # Python is awesome

csv_line = "Alice,30,Engineer"
parts = csv_line.split(",")
print(parts)   # ['Alice', '30', 'Engineer']

# ─── Escape Characters ─────────────────────────────────────────────────────────
print("Line 1\nLine 2")            # newline
print("Column1\tColumn2")          # tab
print("She said \"hello\".")       # escaped quotes
print("Backslash: \\")             # literal backslash
