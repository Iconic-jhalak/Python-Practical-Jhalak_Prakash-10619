class Employee:
    def __init__(self, emp_id, name, department, base_salary=0.0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} ({self.department}) | Pay: Rs.{self.calculate_salary():.2f}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_rate=0.20, da_rate=0.10, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_rate = hra_rate
        self.da_rate = da_rate
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + (self.base_salary * self.hra_rate) + (self.base_salary * self.da_rate) + self.bonus

    def display_info(self):
        return f"[Full-Time] {super().display_info()}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0.0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"[Part-Time] {super().display_info()}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

    def display_info(self):
        return f"[Intern]    {super().display_info()}"


staff = [
    FullTimeEmployee("E101", "Aarav", "CSE", 60000, bonus=5000),
    PartTimeEmployee("E102", "Neha", "Physics", 500, 40),
    Intern("E103", "Rohan", "AI Lab", 15000, 0.90),
    FullTimeEmployee("E104", "Priya", "Maths", 55000, bonus=3000),
]

total_expenditure = 0.0
print("--- MONTHLY PAYROLL REPORT ---")
for emp in staff:
    print(emp.display_info())
    total_expenditure += emp.calculate_salary()

print("-" * 55)
print(f"Total Monthly Expenditure: Rs.{total_expenditure:.2f}")