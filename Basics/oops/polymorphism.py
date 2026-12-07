# Polymorphism

# Theory:
# Polymorphism means "many forms" — the ability of different objects or data types to
# respond to the same interface (method name, function, or operator) in their own way.
# It lets you write flexible, reusable code that works with objects of different classes
# without needing to know their exact concrete types.
#
# Common forms of polymorphism in Python:
# 1. Method Overriding (with inheritance): child classes redefine a parent method.
# 2. Duck Typing: unrelated classes implement the same method name ("if it walks like a duck
#    and quacks like a duck, it's a duck") — no shared parent class is required.
# 3. Operator Overloading: built-in operators (+, ==, <) behave differently per type via
#    dunder/magic methods (__add__, __eq__, __lt__).
# 4. Built-in / Function Polymorphism: functions like len() work on many different types.


# 1. Method Overriding (Inheritance-based Polymorphism)

class Animal:
    def speak(self):
        return "Some generic sound"

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class Cow(Animal):
    def speak(self):
        return "Moo!"

animals = [Dog(), Cat(), Cow()]
for animal in animals:
    print(animal.speak())   # Woof! / Meow! / Moo! -> same call, different behavior


# 2. Duck Typing (No common base class needed)

class Car:
    def move(self):
        print("Driving on the road")

class Boat:
    def move(self):
        print("Sailing on the water")

class Plane:
    def move(self):
        print("Flying in the sky")

def start_journey(vehicle):
    vehicle.move()          # works for ANY object that implements .move()

for v in [Car(), Boat(), Plane()]:
    start_journey(v)


# 3. Operator Overloading & Built-in Polymorphism

# Built-in '+' and len() behave differently depending on the type
print(2 + 3)                # 5       (integer addition)
print("Py" + "thon")        # Python  (string concatenation)
print([1, 2] + [3, 4])      # [1, 2, 3, 4] (list concatenation)

print(len("hello"))         # 5 (characters)
print(len([10, 20, 30]))    # 3 (elements)
print(len({"a": 1, "b": 2}))  # 2 (keys)


# Custom operator overloading using __add__
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(4, 1)
print(v1 + v2)              # Vector(6, 4) -> '+' calls v1.__add__(v2)
