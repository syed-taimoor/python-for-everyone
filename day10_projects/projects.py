# Day 10: Practical Projects
# Project 1: Simple Calculator
# Project 2: To-Do List Application

# ═══════════════════════════════════════════════════════════════════════════════
# PROJECT 1 – Simple Calculator
# ═══════════════════════════════════════════════════════════════════════════════

def calculator():
    """A simple calculator that performs basic arithmetic operations."""
    print("=" * 40)
    print("       Simple Calculator")
    print("=" * 40)
    print("Operations: +  -  *  /  //  %  **")
    print("-" * 40)

    while True:
        expression = input("Enter expression (e.g. 5 + 3) or 'q' to quit: ").strip()

        if expression.lower() == "q":
            print("Goodbye!")
            break

        parts = expression.split()
        if len(parts) != 3:
            print("Please enter: <number> <operator> <number>")
            continue

        try:
            a = float(parts[0])
            operator = parts[1]
            b = float(parts[2])
        except ValueError:
            print("Invalid numbers. Try again.")
            continue

        if operator in ("/", "//", "%") and b == 0:
            print("Error: Division by zero!")
            continue

        if operator == "+":
            result = a + b
        elif operator == "-":
            result = a - b
        elif operator == "*":
            result = a * b
        elif operator == "/":
            result = a / b
        elif operator == "//":
            result = a // b
        elif operator == "%":
            result = a % b
        elif operator == "**":
            result = a ** b
        else:
            print(f"Unknown operator: {operator}")
            continue

        print(f"Result: {a} {operator} {b} = {result}")


# ═══════════════════════════════════════════════════════════════════════════════
# PROJECT 2 – To-Do List Application
# ═══════════════════════════════════════════════════════════════════════════════

def todo_app():
    """A simple command-line To-Do list manager."""
    tasks = []

    menu = """
─── To-Do List ────────────────────────
  1. Add task
  2. View tasks
  3. Complete task
  4. Delete task
  5. Quit
────────────────────────────────────────"""

    while True:
        print(menu)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                tasks.append({"task": task, "done": False})
                print(f"✔ Task added: '{task}'")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if not tasks:
                print("No tasks yet!")
            else:
                print("\nYour Tasks:")
                for i, t in enumerate(tasks, start=1):
                    status = "✓" if t["done"] else " "
                    print(f"  {i}. [{status}] {t['task']}")

        elif choice == "3":
            if not tasks:
                print("No tasks to complete.")
                continue
            for i, t in enumerate(tasks, start=1):
                status = "✓" if t["done"] else " "
                print(f"  {i}. [{status}] {t['task']}")
            try:
                num = int(input("Enter task number to mark complete: "))
                if 1 <= num <= len(tasks):
                    tasks[num - 1]["done"] = True
                    print(f"✔ Task '{tasks[num - 1]['task']}' marked as done!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            if not tasks:
                print("No tasks to delete.")
                continue
            for i, t in enumerate(tasks, start=1):
                print(f"  {i}. {t['task']}")
            try:
                num = int(input("Enter task number to delete: "))
                if 1 <= num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    print(f"✔ Task '{removed['task']}' deleted.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


# ─── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Which project would you like to run?")
    print("1. Simple Calculator")
    print("2. To-Do List App")
    selection = input("Enter 1 or 2: ").strip()

    if selection == "1":
        calculator()
    elif selection == "2":
        todo_app()
    else:
        print("Invalid selection. Running calculator by default.")
        calculator()
