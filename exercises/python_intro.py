# 1. Write a function that takes a string and a single character as parameters.
# The function should return the number of times a character appears in a string.
def count_char(string, char):
    return string.count(char)

# 2. Create a function that receives a number and flips it (for example 1234 turns into 4321)
# Advance: Make it work for float and any str representing a number.
def flip_number(n):
    s = str(n)
    if '.' in s:
        parts = s.split('.')
        return float(parts[0][::-1] + '.' + parts[1][::-1])
    return type(n)(s[::-1]) if isinstance(n, int) else s[::-1]

# 3. Write a function that receives temperature in Celsius and converts it to Fahrenheit.
def celsius_to_fahrenheit(c):
    return c * 9/5 + 32

# 4. Create a function that receives a year, and can tell if the year is a leap year or not.
#Advance: Write it with only one `if`
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# 5. Write a program that will allow you to check the password for complexity
def check_password(password):
    import string
    if (len(password) >= 8 and
        any(char.islower() for char in password) and
        any(char.isupper() for char in password) and
        any(char.isdigit() for char in password) and
        any(char in "@#%&" for char in password)):
        return True
    return False

# 6. Write a function that receives an int and returns the sum of its divisors.
def sum_of_divisors(num):
    return sum(i for i in range(1, num+1) if num % i == 0)

# 7. Write a function that gets an integer that is a certain amount of money.
# The function must break down the number into a minimum number of bills and coins and then print out the received score.
def money_breakdown(amount):
    notes = [200, 100, 50, 20]
    coins = [10, 5, 2, 1]
    result = {}
    for note in notes:
        result[note], amount = divmod(amount, note)
    for coin in coins:
        result[coin], amount = divmod(amount, coin)
    for k in [200,100,50,20,10,5,2,1]:
        if result[k]:
            print(f"{k}: {result[k]}")

# 8. Write a function that takes a number as a parameter and checks if the number is prime or not.
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num0.5)+1):
        if num % i == 0:
            return False
    return True
