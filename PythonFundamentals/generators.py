''''
Generator produces values one at a time, instead of storing all values in memory.
It generates values on demand.
'''
# =========================
# BASIC IDEA
# =========================
def count():
    print("One")
    yield 1

    print("Two")
    yield 2

    print("Three")
    yield 3

g = count()

print(next(g))  #next() tells the generator:"Produce the next value."
print(next(g))
print(next(g))
print("BASIC IDEA ENDS ------")
# =========================
# GENERATOR WITH LOOPS
# =========================
def numbers():
    for i in range(1, 6):
        yield i

g1 = numbers()
print ("GENERATORS WITH LOOPS")
print(next(g1))
print(next(g1))
print(next(g1))
print(next(g1))
print(next(g1))
# print(next(g))   # StopIteration

# =========================
# QS)Generator that yields squares from 1 to 10
# =========================
def squares():
    for i in range(1, 11):
        yield i * i

for square in squares():
    print(square)

# =========================
# INFINITE GENERATOR
# =========================
def infinite():
    n = 5

    while True:
        yield n
        n += 5

g = infinite()

print("Infinite generator example: Table of 5 ")
for i in range(10):
    print(next(g))

'''
GENERATOR NOTES
1. Uses 'yield' instead of 'return'.
2. Produces one value at a time.
3. Saves memory because it does not store all values.
4. Execution pauses at 'yield' and resumes from the same place.
5. next(generator) returns the next value.
6. When all values are exhausted, StopIteration is raised.
7. A generator object can be iterated only once.
   To iterate again, create a new generator.
'''