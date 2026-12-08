m1 = int(input("Enter marks in subject1: "))
m2 = int(input("Enter marks in subject2: "))
m3 = int(input("Enter marks in subject3: "))
m4 = int(input("Enter marks in subject4: "))
m5 = int(input("Enter marks in subject5: "))

total = m1+m2+m3+m4+m5
avg = total /5
percentage = (total/500)*100

print("Total marks scored out of 500:" , total)
print("Average over 5 subjects: ",avg)
print("Result in percentage: " ,percentage)
