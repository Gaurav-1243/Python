# write a program to print the contents of a directory using the os module.
# search online for the function which does that


import os

# 1. Define the directory path ('.' means current folder)
path = '.'

# 2. Get the list of all files and folders
entries = os.listdir(path)

# 3. Print them out
print(f"Contents of '{path}':")
for entry in entries:
    print(entry)