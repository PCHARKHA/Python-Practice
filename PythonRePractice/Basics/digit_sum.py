n = int(input("Enter a 3 digit number: "))
d1= n % 10
d2 = (n // 10) % 10
d3 = n // 100

print("First digit:", d3)
print("Middle digit:", d2)
print("Last digit:", d1)
sum_of_digits = d1 + d2+ d3
print("Sum of digits: " , sum_of_digits)