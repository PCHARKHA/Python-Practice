# Write a Python program that accepts the number of electricity units consumed and calculates the total bill.

# Use the following slab rates:
# Units consumed	Rate per unit
# First 100 units	₹5
# Next 100 units (101–200)	₹7
# Above 200 units	₹10
amt = 0
units = int(input("Enter total number of electricity units: "))
if(units <=100):
    amt = units*5
    units = units - 100
elif(units >100 and units<=200):
    amt = (100 * 5) + (units-100)* 7
else: 
    amt= (100*5)+(100)* 7+(units-200)*10

print(amt)
