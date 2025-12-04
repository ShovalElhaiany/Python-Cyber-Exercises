import string

MIN_PASS_LEN = 8

def check_pass(pwd):
    if len(pwd) < MIN_PASS_LEN:
        raise ValueError(f"Password must be at least {MIN_PASS_LEN} characters long.")
    if not any(char in string.punctuation for char in pwd):
        raise ValueError("Password must contain at least one special character.")
    if not any(char.isdigit() for char in pwd):
        raise ValueError("Password must contain at least one digit.")
    if not any(char.isupper() for char in pwd):
        raise ValueError("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in pwd):
        raise ValueError("Password must contain at least one lowercase letter.")

try:
    pwd = input("Enter password: ")
    check_pass(pwd)
except ValueError as e:
    print("Invalid password:", e)
else:
    print("Valid password.")
finally:
    print("Password check finished.")
