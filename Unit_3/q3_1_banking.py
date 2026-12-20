# Name: Prashant | Roll No: 10995 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0   # percent

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number       # protected
        self.holder = holder
        self.__balance = float(opening_balance)     # private
        self.history = [f"Account opened with {opening_balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:   # overdraft protection
            raise ValueError(f"Insufficient funds. Balance: {self.__balance:.2f}")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = f"Transferred {amount:.2f} to {other.account_number}"
        other.history[-1] = f"Received {amount:.2f} from {self.account_number}"

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest credited {interest:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and 8 <= len(number) <= 12

    def __str__(self):
        return f"{self._account_number} | {self.holder} | Balance: {self.__balance:.2f}"

accounts = {}

def find(prompt):
    num = input(prompt).strip()
    if num not in accounts:
        raise KeyError("Account not found.")
    return accounts[num]

while True:
    print("\n=== BANK MENU ===")
    print("1 Create account  2 Deposit  3 Withdraw  4 Transfer")
    print("5 Show account    6 History  7 Add interest  8 Change interest rate  9 List all  0 Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            num = input("Account number (8-12 digits): ").strip()
            if num in accounts: raise ValueError("Account already exists.")
            name = input("Holder name: ").strip()
            bal = float(input("Opening balance: "))
            accounts[num] = BankAccount(num, name, bal)
            print("Account created.")
        elif ch == "2":
            find("Account no: ").deposit(float(input("Amount: "))); print("Deposited.")
        elif ch == "3":
            find("Account no: ").withdraw(float(input("Amount: "))); print("Withdrawn.")
        elif ch == "4":
            src = find("From account: "); dst = find("To account: ")
            src.transfer(dst, float(input("Amount: "))); print("Transfer complete.")
        elif ch == "5":
            print(find("Account no: "))
        elif ch == "6":
            acc = find("Account no: ")
            for h in acc.history: print(" -", h)
        elif ch == "7":
            acc = find("Account no: "); acc.add_interest(); print(acc)
        elif ch == "8":
            BankAccount.set_interest_rate(float(input("New rate %: "))); print("Rate updated to", BankAccount.interest_rate)
        elif ch == "9":
            for a in accounts.values(): print(a)
            print("Total accounts:", BankAccount.total_accounts)
        elif ch == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
