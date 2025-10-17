import os  # Import the built-in os module

# 1. Get the current working directory
current_dir = os.getcwd()
print("Current working directory:", current_dir)

# This will work only if the parent exists
parent_dir = os.path.dirname(current_dir)
print("Parent directory:", parent_dir)

# 3. Get the user's home directory
home_dir = os.path.expanduser("~")
print("Home directory:", home_dir)

# 4. Join parts of a path together (instead of manually writing full paths)
sample_file = "my_file.txt"
full_path = os.path.join(home_dir, sample_file)
print("Full path to sample file:", full_path)

# 5. Split the path into folder and filename
folder_part, file_part = os.path.split(full_path)
print("Folder part:", folder_part)
print("File name part:", file_part)

# 6. Get the base name and directory name separately
print("Base name:", os.path.basename(full_path))
print("Directory name:", os.path.dirname(full_path))

# 7. Show the environment variables (just a few for example)
print("Environment variables (partial):")
print("  USER:", os.environ.get("USER"))
print("  PATH:", os.environ.get("PATH"))

# Script end
print("Done with os basics.")