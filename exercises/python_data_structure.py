# 1. Create a list containing all squared numbers between 0 and 100 using a while loop.
squares_while = []
i = 0
while i ** 2 <= 100:
    squares_while.append(i ** 2)
    i += 1
print("Squares with while:", squares_while)

# 1. Create a list containing all squared numbers between 0 and 100 using a for loop.
squares_for = []
for i in range(0, 11):  # 10^2 = 100
    squares_for.append(i ** 2)
print("Squares with for:", squares_for)

# 2. Create a list containing all even numbers between 0 and 100 using a while loop.
evens_while = []
i = 0
while i <= 100:
    if i % 2 == 0:
        evens_while.append(i)
    i += 1
print("Evens with while:", evens_while)

# 2. Create a list containing all even numbers between 0 and 100 using a for loop.
evens_for = []
for i in range(0, 101):
    if i % 2 == 0:
        evens_for.append(i)
print("Evens with for:", evens_for)

# 2. Create a list containing all even numbers between 0 and 100 using range().
evens_range = list(range(0, 101, 2))
print("Evens with range:", evens_range)

# 3. Create a function that receives a string and returns a dict with the count of each letter.
def letter_count(string):
    """
    Receives a string and returns a dict containing the occurrence of each letter.
    """
    dic = {}
    for letter in string:
        if letter in dic:
            dic[letter] += 1
        else:
            dic[letter] = 1
    return dic

# Without using if
def letter_count_no_if(string):
    """
    Receives a string and returns a dict containing the occurrence of each letter, without using 'if'.
    """
    dic = {}
    for letter in string:
        dic[letter] = dic.get(letter, 0) + 1
    return dic

# 4. Create a function that receives a list and prints the index and element using enumerate.
def print_list_with_index(lst):
    """
    Receives a list and prints the index and element using enumerate.
    """
    for idx, val in enumerate(lst):
        print(f"Index: {idx}, Value: {val}")

# Do the same for a dict (key and value).
def print_dict_with_index(dic):
    """
    Receives a dict and prints the key and value.
    Note: enumerate is not useful here; use items().
    """
    for key, value in dic.items():
        print(f"Key: {key}, Value: {value}")

# 5. Create a function that receives two lists and returns a list with only the elements that are in both lists.
def intersection_list(lst1, lst2):
    """
    Returns a list with elements that are in both lst1 and lst2.
    """
    # Method 1: Using list comprehension
    return [x for x in lst1 if x in lst2]

def intersection_list_set(lst1, lst2):
    """
    Returns a list with elements that are in both lst1 and lst2 using set intersection.
    """
    return list(set(lst1) & set(lst2))

def intersection_list_loop(lst1, lst2):
    """
    Returns a list with elements that are in both lst1 and lst2 using a for loop.
    """
    result = []
    for x in lst1:
        if x in lst2 and x not in result:
            result.append(x)
    return result

# 6. Create a function that receives a list and performs a left rotation using slicing.
def left_rotate(lst, k=1):
    """
    Receives a list and returns a new list rotated left by k places using slicing.
    Default is 1 rotation.
    """
    k = k % len(lst) if lst else 0
    return lst[k:] + lst[:k]
