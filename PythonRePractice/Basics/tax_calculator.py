# Q14 – Income Tax Calculator (Intermediate)
# Write a Python program that accepts an individual's annual income and calculates tax based on the following slabs:
# Annual income	Tax rate
# Up to ₹2,50,000	0%
# ₹2,50,001–₹5,00,000	5%
# ₹5,00,001–₹10,00,000	10%
# Above ₹10,00,000	20%

income = int(input("Enter annual income: "))
tax=0
if(income <= 250000):
    tax = 0
elif (income > 250000 and income <= 500000):
    tax = tax + 0.05*(income - 250000)
elif(income > 500000 and income <= 1000000):
    tax = 0 + tax + 0.05*(income - 250000) + (income-500000)*0.1
else:
    tax = 0 + tax + 0.05*(income - 250000) + (income-500000)*0.1+ (income - 1000000)*0.2

print("Tax amount: ", tax)