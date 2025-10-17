import csv

filename = "data.csv"

# 1. Write initial data to the CSV file (overwrite)
def write_data():
    data = [
        ["Name", "Age", "City"],
        ["Alice", "30", "New York"],
        ["Bob", "25", "Los Angeles"],
        ["Charlie", "35", "Chicago"]
    ]
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)
    print("Initial data written to file.")

# 2. Read and print data from CSV file
def read_data():
    print("Reading data from file:")
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
    print()

# 3. Append new data rows to CSV file
def append_data():
    new_rows = [
        ["David", "28", "Seattle"],
        ["Eva", "22", "Boston"]
    ]
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)
    print("New data appended to file.")

# 4. Remove rows with a specific name from the CSV file
def remove_data(name_to_remove):
    rows = []
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] != name_to_remove:  # Keep rows not matching the name
                rows.append(row)
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    print(f"Rows with name '{name_to_remove}' removed from file.")

# Run all functions step by step
write_data()
read_data()
append_data()
read_data()
remove_data("Bob")
read_data()