a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Output before swapping:")
print("First number is: ", a)
print("Second number is: ", b)
temp = 0
temp = a
a= b
b= temp

print("Using temporary variable---swapping")
print("First number is: ", a)
print("Second number is: ", b)

#without using temp variable
# b = (a + b)- b
# a = (a+b)-a   ---------->Here a gets modified value

a = a+b
b = a-b
a = a-b

