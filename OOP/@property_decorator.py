class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self._pay = pay  # Notice the underscore, indicating a private variable

    @property
    def email(self):
        """Getter method for email"""
        return f"{self.first.lower()}.{self.last.lower()}@company.com"

    @property
    def fullname(self):
        """Getter method for full name"""
        return f"{self.first} {self.last}"

    @property
    def pay(self):
        """Getter method for pay"""
        return self._pay

    @pay.setter
    def pay(self, value):
        """Setter method for pay"""
        if value < 0:
            raise ValueError("Pay cannot be negative")
        self._pay = value

    @pay.deleter
    def pay(self):
        """Deleter method for pay"""
        print("Deleting pay attribute...")
        del self._pay

# Testing the Employee class
if __name__ == "__main__":
    emp1 = Employee("John", "Doe", 50000)

    # Accessing getter methods
    print(emp1.fullname)  # John Doe
    print(emp1.email)     # john.doe@company.com
    print(emp1.pay)       # 50000

    # Using setter method
    emp1.pay = 55000
    print(emp1.pay)       # 55000

    # Attempting to set a negative pay to demonstrate validation
    try:
        emp1.pay = -1000
    except ValueError as e:
        print(e)  # Pay cannot be negative

    # Using deleter method
    del emp1.pay
    try:
        print(emp1.pay)
    except AttributeError as e:
        print(e)  # 'Employee' object has no attribute '_pay'