import os
from math import pi


# Exercise 1
##################################################################
def name_space_checking(name: str) -> bool:
    return name in globals()

# Exercise 2
##################################################################
def circle_area(radius: int) -> int:
    return pi * radius ** 2

def triangle_area(height: int, width: int) -> int:
    return height * width / 2

def rectangle_area(height: int, width: int) -> int:
    return height * width

# Exercise 3
##################################################################

def print_details():
    print(f"Operation system name: {os.name}")
    print(f"Logged-in user: {os.getlogin()}")
    print(f"Current Working Directory: {os.getcwd()}")

# Exercise 4
##################################################################
def print_reversed_args(*args):
    for arg in reversed(args):
        print(arg)

# Exercise 5
##################################################################
def find_file_path(filename, search_path="."):
    for root, dirs, files in os.walk(search_path):
        if filename in files:
            return os.path.join(root, filename)
    return None

def change_permission(file_path):
    if os.access(file_path, os.X_OK):
        print("Executable permission existing")
    else:
        os.chmod(file_path, 0o750)
        print("The permission has been changed.")
