#Extract and display the last digit.
#Remove the last digit and display the remaining number.
#Calculate and display its square.
#Calculate and display its cube.

n = int(input("Enter any number: "))
print("Last digit of the number is:" , n % 10)
numrem = n // 10
print("Displaying remaining number: " , numrem)
print("Square of the number is: " , n**2)
print("Cube of the number is: " , n**3)

#Remember : we can only concatenate strings, not integers and string so use comma
