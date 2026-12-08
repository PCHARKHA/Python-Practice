base_b =int(input("Base number: "))
exp_e = int (int(input("Exponent: ")))

result = 1
for i in range(1,exp_e):
    result = base_b * base_b

print(result)