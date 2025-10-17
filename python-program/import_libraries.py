# 1. Importing the math library
import math

# using math.sqrt() to find square root
number: int = 16
print("Square root of", number, "is:", math.sqrt(number))

# using math.pi for π value
pi_value: float = math.pi
print("Value of Pi:", pi_value)

# 2. Importing datetime
import datetime

# Get current date and time
current_time: datetime.datetime = datetime.datetime.now()
print("\nCurrent Date and Time:", current_time)

# Extract only the date
today_date: datetime.date = current_time.date()
print("Today's Date:", today_date)

# 3. Importing random to generate random numbers
import random

# Generate a random number
random_number: int = random.randint(1, 10)
print("\nRandom Number between 1 and 10:", random_number)

# Choose a random element from a list
fruits: list[str] = ["apple", "banana", "cherry", "mango"]
random_fruit: str = random.choice(fruits)
print("Random fruit:", random_fruit)

# 4. Importing os
import os

# Get current working directory
current_directory: str = os.getcwd()
print("\nCurrent Working Directory:", current_directory)

# List files in the current directory
files_list: list[str] = os.listdir()
print("Files in this folder:", files_list)

# 5. Importing sys
import sys

# Display Python version
python_version: str = sys.version
print("\nPython Version Info:", python_version)

# 6. Importing statistics
import statistics

# Calculate mean and median
data: list[int] = [10, 20, 30, 40, 50]
mean_value: float = statistics.mean(data)
median_value: float = statistics.median(data)
print("\nData:", data)
print("Mean:", mean_value)
print("Median:", median_value)