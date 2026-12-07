# Error Handling (Exceptions)

# Theory:
# Errors in Python fall into two main categories:
# 1. Syntax Errors: mistakes in code structure detected before the program runs (cannot be caught).
# 2. Exceptions: runtime errors that occur while a valid program is executing
#    (e.g., ZeroDivisionError, ValueError, TypeError, FileNotFoundError, KeyError).
#
# Error handling lets a program catch exceptions and recover gracefully instead of crashing.
#
# Core keywords:
# - try:     wrap code that might raise an exception.
# - except:  handle specific exception(s) if an error occurs inside try.
# - else:    runs ONLY if the try block succeeded with NO exceptions.
# - finally: ALWAYS runs (whether an exception occurred or not) — ideal for cleanup
#            such as closing files or database connections.
# - raise:   manually trigger an exception when invalid conditions occur.
#
# Best practice: always catch specific exceptions (e.g. ValueError) rather than a bare
# `except:` so you don't accidentally hide unexpected bugs.


# 1. Basic try / except (handling multiple specific exceptions)

def divide(a, b):
    try:
        result = int(a) / int(b)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    except ValueError as e:
        print(f"Error: Invalid number ({e})")
    else:
        print(f"Result: {result}")


divide(10, 2)       # Result: 5.0
divide(10, 0)       # Error: Cannot divide by zero
divide("abc", 2)    # Error: Invalid number (invalid literal for int() with base 10: 'abc')


# 2. try / except / else / finally flow

def read_item(items, index):
    try:
        value = items[index]
    except IndexError:
        print(f"Index {index} is out of range")
    else:
        print(f"Found item: {value}")     # runs only if no exception occurred
    finally:
        print("Cleanup: lookup finished")  # always runs


read_item(["a", "b", "c"], 1)   # Found item: b  -> Cleanup: lookup finished
read_item(["a", "b", "c"], 10)  # Index 10 is out of range -> Cleanup: lookup finished


# 3. Raising exceptions manually with `raise`

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age


try:
    set_age(-5)
except ValueError as e:
    print(f"Caught raised error: {e}")  # Caught raised error: Age cannot be negative


# 4. Custom Exceptions (subclassing Exception)
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Tried to withdraw {amount}, but balance is {balance}")
        self.balance = balance
        self.amount = amount


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount


try:
    withdraw(100, 250)
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")
    # Transaction failed: Tried to withdraw 250, but balance is 100
