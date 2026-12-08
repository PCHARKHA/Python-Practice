# =========================
# LAMBDA FUNCTIONS
# =========================

"""
A lambda function is a small anonymous (unnamed) function.

Syntax:
lambda arguments: expression

It is generally used for short onetime operations and is commonly
used with functions like map(), filter(), and sorted().
"""

# =========================
# BASIC LAMBDA FUNCTION
# =========================

square = lambda x: x * x
print("Square of 5:", square(5))

# =========================
# LAMBDA WITH MULTIPLE ARGUMENTS
# =========================

add = lambda a, b: a + b
print("Sum:", add(10, 20))

multiply = lambda a, b, c: a * b * c
print("Product:", multiply(2, 3, 4))

# =========================
# USING LAMBDA WITH map()
# =========================

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares)

# =========================
# USING LAMBDA WITH filter()
# =========================

numbers = [10, 15, 20, 25, 30]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)

# =========================
# USING LAMBDA WITH sorted()
# =========================

students = [
    ("Rahul", 85),
    ("Ankit", 92),
    ("Priya", 78)
]

sorted_students = sorted(students, key=lambda student: student[1])

print("Sorted by Marks:")
print(sorted_students)

# =========================
# INTERVIEW NOTE
# =========================

"""
Lambda functions:
1. Are anonymous functions.
2. Can have any number of arguments.
3. Can contain only one expression.
4. Automatically return the result of that expression.
"""