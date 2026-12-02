import datetime
import random
import threading
import time
import tax_utils  # Q8: Import custom module

# Q9 (Part A): Custom Exception
class InvalidSalaryError(Exception):
    pass

# Q1: Class & Constructor
class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.__basic_salary = 0  # Q3: Private attribute
        self.set_salary(basic_salary)
        # Q7: datetime & random modules
        self.joining_date = datetime.date.today()
        self.payslip_id = random.randint(1000, 9999)

    # Q3: Getter and Setter
    def get_salary(self):
        return self.__basic_salary

    def set_salary(self, salary):
        if salary <= 0:
            raise InvalidSalaryError("Salary must be greater than 0!")
        self.__basic_salary = salary

    # Q4: Core Business Logic
    def calculate_net_salary(self):
        sal = self.__basic_salary
        hra = sal * 0.20 if sal >= 50000 else sal * 0.10
        tax = tax_utils.calculate_tax(sal)  # Q8 usage
        return sal + hra - tax

    # Q9 (Part B): Operator Overloading (+)
    def __add__(self, other):
        return self.__basic_salary + other.__basic_salary

    # Q2: Display Method
    def display(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Payslip: #{self.payslip_id}")
        print(f"Joined: {self.joining_date} | Basic: {self.__basic_salary} | Net: {self.calculate_net_salary()}")

# Q5: Container Class (Composition)
class Department:
    def __init__(self, dept_name):
        self.dept_name = dept_name
        self.employees = []  # Holds Employee objects

    def add_employee(self, emp):
        self.employees.append(emp)

    def show_all(self):
        print(f"\n--- Department: {self.dept_name} ---")
        for emp in self.employees:
            emp.display()

# Q10: Multithreading Function
def generate_report():
    print("\nGenerating Payroll Report...")
    time.sleep(1)
    print("Payroll Report Ready!")

# --- Execution Block ---
# Q6: Exception Handling
try:
    e1 = Employee(101, "Avdhut", 60000)
    e2 = Employee(102, "Siddharth", 40000)

    # Q2: Display individual objects
    e1.display()
    e2.display()

    # Q5: Composition usage
    dept = Department("IT")
    dept.add_employee(e1)
    dept.add_employee(e2)
    dept.show_all()

    # Q9: Operator Overloading usage
    print(f"\nCombined Basic Salary: {e1 + e2}")

    # Test Exception Handling (Uncomment to test error)
    # e3 = Employee(103, "Test", -500)

except InvalidSalaryError as e:
    print("Custom Error Caught:", e)
except ValueError:
    print("Invalid numeric input!")

# Q10: Start & Join Thread
t1 = threading.Thread(target=generate_report)
t1.start()
t1.join()
