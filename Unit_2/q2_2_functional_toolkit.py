# Name: Prashant | Roll No: 10995 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0   # global counter

def track():
    global operations
    operations += 1

# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)

def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])

def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)

# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_var = f"{greeting}, {name}{punctuation}"   # local scope
    return local_var

def scope_demo():
    track()
    x = "local x"
    print("Inside function :", x)
    print("Global counter  :", operations)

# ---------- (c) Pipeline ----------
def pipeline(data, discount=10):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

def read_list():
    try:
        return [float(x) if "." in x else int(x) for x in input("Enter numbers separated by spaces: ").split()]
    except ValueError:
        print("Invalid list.")
        return []

while True:
    print("\n=== FUNCTIONAL TOOLKIT ===")
    print("1. Recursion (Fibonacci, Factorial, List Sum, Binary Search)")
    print("2. Arguments & Scope demo")
    print("3. Lambda/Filter/Map pipeline")
    print("0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        try:
            n = int(input("Enter n (>=0): "))
            if n < 0: raise ValueError
            print("Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
            print(f"{n}! = {factorial(n)}")
            lst = read_list()
            print("Recursive sum:", list_sum(lst))
            srt = sorted(lst)
            t = float(input("Binary search target: "))
            idx = binary_search(srt, t)
            print(f"Sorted list: {srt}\nFound at index {idx}" if idx != -1 else "Target not found.")
        except ValueError:
            print("Please enter valid numbers.")
    elif ch == "2":
        print(greet("Asha"))
        print(greet("Ravi", "Welcome"))
        print(greet(punctuation="?", name="Meera", greeting="Hi"))   # keyword args
        scope_demo()
    elif ch == "3":
        data = read_list()
        if data:
            c, e, d, s = pipeline(data)
            print("After removing negatives:", c)
            print("Evens:", e)
            print("10% discounted values:", d)
            print("Squares of evens:", s)
    elif ch == "0":
        print(f"Total operations executed: {operations}")
        break
    else:
        print("Invalid choice.")
