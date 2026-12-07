# Encapsulation

# Theory:
# Encapsulation is the bundling of data (attributes) and methods that operate on that data
# into a single unit (a class), while restricting direct access to internal state.
# It protects data integrity by preventing accidental or invalid modifications and hides
# internal implementation details behind a controlled public interface.
#
# Python uses naming conventions for access control (no strict private keyword):
# - Public (name): accessible from anywhere.
# - Protected (_name): single underscore; convention meaning "internal / subclass use only".
# - Private (__name): double underscore; triggers name mangling (_ClassName__name) to prevent
#   accidental direct access or overriding in subclasses.
# Controlled access is typically provided through methods or @property getters/setters.


# 1. Public, Protected, and Private attributes

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner              # public attribute
        self._account_type = "Savings"  # protected attribute (convention)
        self.__balance = balance        # private attribute (name-mangled)

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive")
        elif amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount

    def get_balance(self):              # controlled read access (getter)
        return self.__balance


acc = BankAccount("Alice", 1000)
print(acc.owner)            # Alice   -> public, accessible directly
print(acc._account_type)    # Savings -> works, but discouraged outside the class

# print(acc.__balance)      # AttributeError: 'BankAccount' object has no attribute '__balance'
print(acc.get_balance())    # 1000    -> proper way to read private data

acc.deposit(500)
acc.withdraw(200)
print(acc.get_balance())    # 1300

acc.withdraw(5000)          # Insufficient funds -> validation prevents invalid state

# Name mangling: Python internally renames __balance to _BankAccount__balance
print(acc._BankAccount__balance)  # 1300 (possible, but breaks encapsulation)


# 2. Pythonic Getters & Setters using @property

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius      # calls the setter below for validation

    @property
    def celsius(self):              # getter -> accessed like an attribute: temp.celsius
        return self._celsius

    @celsius.setter
    def celsius(self, value):       # setter -> validates on assignment: temp.celsius = ...
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero (-273.15 C)")
        self._celsius = value

    @property
    def fahrenheit(self):           # computed read-only property
        return (self._celsius * 9 / 5) + 32


temp = Temperature(25)
print(temp.celsius)         # 25
print(temp.fahrenheit)      # 77.0

temp.celsius = 100          # invokes @celsius.setter
print(temp.fahrenheit)      # 212.0

# temp.celsius = -300       # ValueError: Temperature cannot be below absolute zero (-273.15 C)
