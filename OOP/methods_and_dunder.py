class Employee:
    # Class variable shared by all instances
    raise_amount = 1.04
    num_of_emps = 0

    def __init__(self, first, last, pay):
        """Magic method to initialize the instance"""
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f"{first.lower()}.{last.lower()}@company.com"
        Employee.num_of_emps += 1

    def fullname(self):
        """Instance method: Returns full name"""
        return f"{self.first} {self.last}"

    def apply_raise(self):
        """Instance method: Apply raise to pay"""
        self.pay = int(self.pay * self.raise_amount)

    @classmethod
    def set_raise_amt(cls, amount):
        """Class method: Set raise amount for all employees"""
        cls.raise_amount = amount

    @classmethod
    def from_string(cls, emp_str):
        """Class method: Create Employee from hyphen-separated string"""
        first, last, pay = emp_str.split('-')
        return cls(first, last, int(pay))

    @staticmethod
    def is_workday(day):
        """Static method: Returns True if the day is a weekday"""
        return day.weekday() < 5  # 0=Monday, 6=Sunday

    def __repr__(self):
        """Magic method: Official string representation of object"""
        return f"Employee('{self.first}', '{self.last}', {self.pay})"

    def __str__(self):
        """Magic method: Informal string representation for end-user"""
        return f"{self.fullname()} - {self.email}"


# Testing the class and methods
if __name__ == "__main__":
    import datetime

    emp1 = Employee("John", "Doe", 50000)
    print(emp1)  # Calls __str__
    print(repr(emp1))  # Calls __repr__

    # Instance methods
    print(emp1.fullname())
    emp1.apply_raise()
    print(f"Pay after raise: {emp1.pay}")

    # Class methods
    Employee.set_raise_amt(1.05)
    emp1.apply_raise()
    print(f"Pay after second raise with updated raise amount: {emp1.pay}")

    emp_str = "Jane-Doe-60000"
    emp2 = Employee.from_string(emp_str)
    print(emp2)

    # Static method
    today = datetime.date.today()
    print(f"Is today a workday? {Employee.is_workday(today)}")

