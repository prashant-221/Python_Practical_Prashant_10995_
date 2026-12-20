# Name: Prashant | Roll No: 10995 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b          # may raise ZeroDivisionError
    if op == "pow": return math.pow(a, b)   # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log": return math.log(a)  # ValueError if a <= 0
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")

BINARY = {"+", "-", "*", "/", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}

while True:
    print("\nOperations: + - * / pow sqrt log sin cos tan | 'history' | 'quit'")
    op = input("Operation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(f"{i}. {h}")
        if not history: print("No history yet.")
        continue
    status = "FAILED"
    try:
        if op in BINARY:
            a = float(input("First number: ")); b = float(input("Second number: "))
            result = calculate(op, a, b); expr = f"{a} {op} {b}"
        elif op in UNARY:
            a = float(input("Number (degrees for trig): "))
            result = calculate(op, a); expr = f"{op}({a})"
        else:
            raise ValueError("Unknown operation.")
    except ValueError as e:
        print("Value error:", e)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result too large.")
    except NegativeSqrtError as e:
        print("Custom error:", e)
    else:
        result = round(result, 10)
        print(f"Result: {expr} = {result}")
        history.append(f"{expr} = {result}")
        status = "SUCCESS"
    finally:
        print(f"[AUDIT] Operation '{op}' -> {status} | valid calculations so far: {len(history)}")
print("Calculator closed.")
