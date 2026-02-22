# Day 8: File Handling
# Topic: Reading, Writing, and Appending Files; Working with CSV

import os
import csv

# ─── Writing to a File ─────────────────────────────────────────────────────────
with open("sample.txt", "w") as file:
    file.write("Hello, File World!\n")
    file.write("This is line 2.\n")
    file.write("Python makes file handling easy.\n")

print("File written successfully.")

# ─── Reading a File (entire content) ──────────────────────────────────────────
with open("sample.txt", "r") as file:
    content = file.read()
    print("─── Full Content ───")
    print(content)

# ─── Reading Line by Line ──────────────────────────────────────────────────────
with open("sample.txt", "r") as file:
    print("─── Line by Line ───")
    for line_number, line in enumerate(file, start=1):
        print(f"Line {line_number}: {line}", end="")
print()

# ─── Reading into a List ───────────────────────────────────────────────────────
with open("sample.txt", "r") as file:
    lines = file.readlines()   # list of strings

print("Number of lines:", len(lines))

# ─── Appending to a File ───────────────────────────────────────────────────────
with open("sample.txt", "a") as file:
    file.write("This line was appended.\n")

print("Line appended.")

# ─── Checking if a File Exists ─────────────────────────────────────────────────
if os.path.exists("sample.txt"):
    print("sample.txt exists, size:", os.path.getsize("sample.txt"), "bytes")

# ─── Working with CSV Files ────────────────────────────────────────────────────
students = [
    ["Name", "Age", "Grade"],
    ["Alice", 20, "A"],
    ["Bob", 22, "B"],
    ["Carol", 21, "A"],
]

# Write CSV
with open("students.csv", "w", newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(students)

print("CSV written.")

# Read CSV
with open("students.csv", "r") as csv_file:
    reader = csv.DictReader(csv_file)
    print("─── CSV Content ───")
    for row in reader:
        print(f"  {row['Name']}, Age {row['Age']}, Grade {row['Grade']}")

# ─── Handling File Errors ──────────────────────────────────────────────────────
try:
    with open("nonexistent.txt", "r") as f:
        data = f.read()
except FileNotFoundError:
    print("Error: The file was not found.")

# ─── Cleanup temporary files ───────────────────────────────────────────────────
for temp_file in ("sample.txt", "students.csv"):
    if os.path.exists(temp_file):
        os.remove(temp_file)
        print(f"Removed {temp_file}")
