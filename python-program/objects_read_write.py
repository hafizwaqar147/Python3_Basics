# Write some text to a file
file_name = "example.txt"

# Open the file in write mode ('w') - this will create the file if it doesn't exist
file = open(file_name, "w")

# Write lines to the file
file.write("Hello, this is my first file!\n")
file.write("I am learning how to write and read files in Python.\n")

# Close the file to save the changes
file.close()

print(f"Data written to file '{file_name}' successfully.")

# Now, read the content from the file

# Open the file in read mode ('r')
file = open(file_name, "r")

# Read the entire content of the file
content = file.read()

# Print the content
print("Content of the file:")
print(content)

# Close the file after reading
file.close()

print("File reading finished.")