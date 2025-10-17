# String variables
message: str = "Hello World"
greeting: str = 'Welcome to Python 3'

# Integer variable
age: int = 25

# Float variable
price: float = 99.99

# Boolean variable
is_active: bool = True

# None (represents no value)
nothing = None

print(message)
print(greeting)
print("Age:", age)
print("Price:", price)
print("Active:", is_active)
print("Nothing:", nothing)

# List variable
fruits: list = ["apple", "banana", "cherry"]
print("\nFruits List:", fruits)
print("First Fruit:", fruits[0])

# Tuple variable
colors: tuple = ('red', 'green', 'blue')
print("\nTuple:", colors)

# Dictionary variable
person: dict = {
    "name": "Alice",
    "age": 30,
    "city": "Lahore"
}
print("\nDictionary:", person)
print("Name:", person["name"])

# if-else statment
number = 10
if number > 5:
    print("\nNumber is greater than 5")
else:
    print("\nNumber is 5 or less")

# For loop
print("\nLoop through list:")
for fruit in fruits:
    print("-", fruit)

# While loop
count = 0
while count < 3:
    print("Count is:", count)
    count += 1

# Function
def greet(name: str):
    return f"Hello, {name}!"

print("\nFunction Output:", greet("Hafiz"))