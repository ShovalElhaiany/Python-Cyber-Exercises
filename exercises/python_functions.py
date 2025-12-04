# Exercise 1
##############################################################
words = ["apple", "banana", "orange", "grape", "kiwi"]
words_to_remove = ["banana", "grape"]

# Using filter() with a lambda function
lambda_func = lambda word: word not in words_to_remove
filtered_words = list(filter(lambda_func, words))
print(filtered_words)

# Exercise 2
##############################################################
numbers = ["5", "2", "4", "1", "3"]

# Using sorted() with a lambda function
sorted_numbers = sorted(numbers, key=lambda x: int(x))
print(sorted_numbers)

# Exercise 3
##############################################################
numbers = [1, 2, 3, 4, -5]

# Using sum() with a lambda function
sum_func = lambda: sum(numbers)
print(sum_func())

# Exercise 4
##############################################################
list_num = [1, 2, 3, 4, 5]

new_list = [num ** 2 for num in list_num if num % 2 == 0]
print(new_list)

# Exercise 5
##############################################################
products = {"apple": 1 , "banana": 2, "orange": 3, "grape":4, "kiwi": 5}

def apply_discount(products):
    return {product: price * 0.9 for product, price in products.items()}

discounted = apply_discount(products)
print(discounted)

# Exercise 6
##############################################################
GEMATRIA_TABLE = {
    'א': 1,   'ב': 2,   'ג': 3,   'ד': 4,   'ה': 5,
    'ו': 6,   'ז': 7,   'ח': 8,   'ט': 9,   'י': 10,
    'כ': 20,  'ך': 20,  'ל': 30,  'מ': 40,  'ם': 40,
    'נ': 50,  'ן': 50,  'ס': 60,  'ע': 70,  'פ': 80,
    'ף': 80,  'צ': 90,  'ץ': 90,  'ק': 100, 'ר': 200,
    'ש': 300, 'ת': 400
}

def gematria(word):
    return sum(GEMATRIA_TABLE.get(char, 0) for char in word)

print(gematria("שלום"))  # 936
print(gematria("אינפיניטי לאבס"))  # 323

# Exercise 7
##############################################################
def luhn(card_number):
    digits = [int(d) for d in str(card_number)]
    checksum = 0
    double = False
    for d in reversed(digits):
        if double:
            d *= 2
            if d > 9:
                d -= 9
        checksum += d
        double = not double
    return checksum % 10 == 0

print(luhn("49927398716"))  # True
print(luhn("49927398717"))  # False
