# Name: Prashant | Roll No: 10995 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance, Overriding, Polymorphism)

class Employee:
    def __init__(self, emp_id, name, department, base_salary=0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{self.__class__.__name__:<18}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department)
        self.stipend, self.attendance_pct = stipend, attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.stipend * factor if self.attendance_pct >= 75 else self.stipend * factor * 0.8

staff = [
    FullTimeEmployee(101, "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
    FullTimeEmployee(102, "Prof. Iyer", "Maths", 75000, 25, 12, 8000),
    PartTimeEmployee(201, "Neha Verma", "English", 500, 80),
    PartTimeEmployee(202, "Karan Singh", "Library", 350, 96),
    Intern(301, "Riya Patel", "CS", 12000, 92),
    Intern(302, "Aman Gupta", "CS", 12000, 70),
]

print("=" * 72)
print(f"{'MONTHLY PAYROLL REPORT':^72}")
print("=" * 72)
print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary (Rs)':>12}")
print("-" * 72)
total = 0
for emp in staff:                      # polymorphic call
    sal = emp.calculate_salary()
    total += sal
    print(f"{emp.display_info()}{sal:>12,.2f}")
print("-" * 72)
print(f"{'TOTAL EXPENDITURE':<50}{total:>12,.2f}")
