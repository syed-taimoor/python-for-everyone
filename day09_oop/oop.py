# Day 9: Object-Oriented Programming (OOP)
# Topic: Classes, Objects, Inheritance, Encapsulation, and Polymorphism

# ─── Defining a Class ──────────────────────────────────────────────────────────
class Animal:
    # Class variable – shared by all instances
    kingdom = "Animalia"

    def __init__(self, name, sound):
        # Instance variables – unique to each object
        self.name = name
        self.sound = sound

    def speak(self):
        print(f"{self.name} says {self.sound}!")

    def __str__(self):
        return f"Animal({self.name})"

    def __repr__(self):
        return f"Animal(name={self.name!r}, sound={self.sound!r})"


# Creating objects (instances)
dog = Animal("Dog", "Woof")
cat = Animal("Cat", "Meow")

dog.speak()   # Dog says Woof!
cat.speak()   # Cat says Meow!
print(dog)    # Animal(Dog)
print(repr(cat))

# ─── Inheritance ───────────────────────────────────────────────────────────────
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Woof")
        self.breed = breed

    def fetch(self, item):
        print(f"{self.name} fetches the {item}!")

    def speak(self):
        # Override parent method
        print(f"{self.name} barks loudly: WOOF WOOF!")


buddy = Dog("Buddy", "Labrador")
buddy.speak()           # overridden method
buddy.fetch("ball")
print(f"Breed: {buddy.breed}")
print(f"Kingdom: {buddy.kingdom}")  # inherited class variable

# ─── Encapsulation ─────────────────────────────────────────────────────────────
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance   # _balance is "protected" by convention

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited ${amount:.2f}. Balance: ${self._balance:.2f}")

    def withdraw(self, amount):
        if amount > self._balance:
            print("Insufficient funds!")
        elif amount > 0:
            self._balance -= amount
            print(f"Withdrew ${amount:.2f}. Balance: ${self._balance:.2f}")

    @property
    def balance(self):
        return self._balance


account = BankAccount("Alice", 100)
account.deposit(50)
account.withdraw(30)
account.withdraw(200)
print("Current balance:", account.balance)

# ─── Polymorphism ──────────────────────────────────────────────────────────────
class Cat(Animal):
    def speak(self):
        print(f"{self.name} purrs: Purrr...")


class Duck(Animal):
    def __init__(self, name):
        super().__init__(name, "Quack")

    def speak(self):
        print(f"{self.name} goes Quack Quack!")


animals = [Dog("Rex", "German Shepherd"), Cat("Whiskers", "Meow"), Duck("Donald")]
for animal in animals:
    animal.speak()   # each subclass uses its own speak()

# ─── Class and Static Methods ──────────────────────────────────────────────────
class MathHelper:
    PI = 3.14159

    @classmethod
    def circle_area(cls, radius):
        return cls.PI * radius ** 2

    @staticmethod
    def is_even(number):
        return number % 2 == 0


print(f"Circle area (r=5): {MathHelper.circle_area(5):.2f}")
print("Is 4 even?", MathHelper.is_even(4))
print("Is 7 even?", MathHelper.is_even(7))
