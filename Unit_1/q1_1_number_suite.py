# Name: Prashant | Roll No: 10995 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def get_int(prompt):
    """Read a positive integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value <= 0:
            print("  Please enter a number greater than 0.")
            continue
        return value

def prime_factors_and_check():
    n = get_int("Enter a number: ")
    is_prime = n > 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
    print(f"{n} is {'a prime' if is_prime else 'not a prime'} number.")
    factors, m, d = [], n, 2
    while m > 1 and n > 1:
        while m % d == 0:
            factors.append(d)
            m //= d
        d += 1
    print("Prime factors:", factors if factors else "none (n = 1)")

def armstrong_palindrome():
    n = get_int("Enter a number: ")
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    print(f"{n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    rev, temp = 0, n
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    print(f"{n} is {'a Palindrome' if rev == n else 'not a Palindrome'}.")

def gcd_lcm():
    a = get_int("Enter first number: ")
    b = get_int("Enter second number: ")
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")

def pyramid():
    rows = get_int("Number of rows: ")
    for i in range(1, rows + 1):
        line = ""
        for _ in range(rows - i):
            line += "  "
        for j in range(1, i + 1):
            line += f"{j:<2}"
        for j in range(i - 1, 0, -1):
            line += f"{j:<2}"
        print(line)

def future_option():
    pass  # placeholder for a future option

while True:
    print("\n===== NUMBER SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD & LCM")
    print("4. Numeric pyramid")
    print("5. (Coming soon)")
    print("0. Exit")
    choice = input("Choose an option: ").strip()
    if choice not in ("0", "1", "2", "3", "4", "5"):
        print("Invalid choice, try again.")
        continue              # re-prompt invalid choice
    if choice == "0":
        print("Goodbye!")
        break                 # exit
    elif choice == "1":
        prime_factors_and_check()
    elif choice == "2":
        armstrong_palindrome()
    elif choice == "3":
        gcd_lcm()
    elif choice == "4":
        pyramid()
    else:
        future_option()
        print("This option is not available yet.")
