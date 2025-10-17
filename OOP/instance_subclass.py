class Employee:
    # Class variable shared by all instances
    raise_amount = 1.04
    num_of_emps = 0

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f"{first.lower()}.{last.lower()}@company.com"

        # Increment the number of employees
        Employee.num_of_emps += 1

    def fullname(self):
        """Instance method: Accesses instance variables."""
        return f"{self.first} {self.last}"

    def apply_raise(self):
        """Instance method: Applies raise to the pay."""
        self.pay = int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amt(cls, amount):
        """Class method: Modifies class variable."""
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        """Class method: Creates instance from a string."""
        first, last, pay = emp_str.split('-')
        return cls(first, last, pay)

    @staticmethod
    def is_workday(day):
        """Static method: Checks if a day is a workday."""
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True

# Testing the methods
if __name__ == "__main__":
    # Creating an employee instance
    emp1 = Employee("John", "Doe", 50000)

    # Accessing instance methods
    print(emp1.fullname())  # Output: John Doe
    print(emp1.email)       # Output: john.doe@company.com

    # Applying raise using instance method
    emp1.apply_raise()
    print(emp1.pay)         # Output: 52000

    # Using class method to set raise amount
    Employee.set_raise_amt(1.05)
    print(emp1.raise_amount)  # Output: 1.05

    # Creating an employee instance using class method from string
    emp_str = "Jane-Doe-60000"
    emp2 = Employee.from_string(emp_str)
    print(emp2.fullname())    # Output: Jane Doe
    print(emp2.pay)          # Output: 60000

    # Using static method to check if a day is a workday
    import datetime
    my_date = datetime.date(2025, 10, 18)
    print(Employee.is_workday(my_date))  # Output: False (since it's a Saturday)