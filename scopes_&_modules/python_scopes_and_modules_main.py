import sys

from python_scopes_and_modules import *

if __name__ == "__main__":

# Exercise 1
##################################################################
    print("\nExercise 1")
    print("######################")
    print(name_space_checking("name_space_checking"))
    print(name_space_checking("no_name"))

# Exercise 2
##################################################################
    print("\nExercise 2")
    print("######################")
    print(circle_area(1))
    print(triangle_area(2, 3))
    print(rectangle_area(4, 5))

# Exercise 3
##################################################################
    print("\nExercise 3")
    print("######################")
    print_details()

# Exercise 4
##################################################################
    print("\nExercise 4")
    print("######################")
    print_reversed_args(*sys.argv)

# Exercise 5
##################################################################
print("\nExercise 5")
print("######################")
filename = "python_scopes_and_modules.py"
file_path = find_file_path(filename)

if file_path:
    change_permission(file_path)
else:
    print("File not found")
