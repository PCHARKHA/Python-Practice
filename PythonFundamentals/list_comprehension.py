# =========================
# LIST COMPREHENSIONS
# =========================
"""
List comprehension is a concise way to create lists.
Syntax:
new_list = [expression for item in iterable]
"""

# =========================
# BASIC LIST COMPREHENSION
# =========================

numbers = [1, 2, 3, 4, 5]
squares = [num ** 2 for num in numbers]
print("Squares:", squares)

# =========================
# LIST COMPREHENSION WITH IF
# =========================

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = [num for num in numbers if num % 2 == 0]
print("Even Numbers:", even_numbers)

# =========================
# LIST COMPREHENSION WITH IF-ELSE
# =========================
numbers = [1, 2, 3, 4, 5]
result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print(result)

# =========================
# USING A STRING
# =========================
word = "Python"
letters = [char for char in word]
print(letters)

# =========================
# NESTED LOOP
# =========================
pairs = [(x, y) for x in [1, 2, 3] for y in [4, 5]]
print("Pairs:", pairs)

# =========================
# APPLYING A FUNCTION
# =========================
words = ["apple", "banana", "kiwi"]
uppercase = [word.upper() for word in words]
print("Uppercase Words:", uppercase)

# =========================
# INTERVIEW NOTE
# =========================

"""
Basic:
[expression for item in iterable]

With if:
[expression for item in iterable if condition]

With if-else:
[true_value if condition else false_value for item in iterable]

Nested loop:
[expression for item1 in iterable1 for item2 in iterable2]
"""