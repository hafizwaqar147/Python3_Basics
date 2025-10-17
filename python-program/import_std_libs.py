import os      
import sys     
import math    
import random  

# Print current working directory
current_folder = os.getcwd()
print("Current folder is:", current_folder)

# Get the name of the operating system
os_name = os.name
print("Your OS name is:", os_name)

# Print the path of the Python interpreter
python_path = sys.executable
print("Python is running from:", python_path)

# Use math to find the square root of a number
number = 25
square_root = math.sqrt(number)
print("Square root of 25 is:", square_root)

# Generate a random number
random_number = random.randint(1, 10)
print("Random number between 1 and 10 is:", random_number)

# Make a simple function to say hello
def say_hello(name):
    print("Hello", name)

# Call the function
say_hello("Alice")

# End of script
print("Script finished.")