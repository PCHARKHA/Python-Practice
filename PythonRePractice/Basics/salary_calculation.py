# Write a Python program that accepts an employee's basic salary and calculates:
# 1. HRA = 20% of basic salary
# 2. DA = 10% of basic salary
# 3. PF deduction = 12% of basic salary
# 4. Gross salary = Basic salary + HRA + DA
# 5. Net salary = Gross salary − PF

basic_salary = int(input("Enter basic salary:"))
HRA = (20/100)*basic_salary
DA = (10/100)*basic_salary
PF_deduct = (12/100)*basic_salary
gross_salary = basic_salary + HRA + DA
net_salary = gross_salary - PF_deduct

print("Basic Salary:", basic_salary)
print("HRA:", HRA)
print("DA:", DA)
print("PF Deduction:", PF_deduct)
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)
