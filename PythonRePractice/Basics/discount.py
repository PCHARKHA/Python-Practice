# Q13 – Discount Calculator (Intermediate)
# Write a Python program that accepts the marked price of a product and calculates the final price after applying a discount based on the following rules:
# Marked price	Discount
# Below ₹1,000	5%
# ₹1,000–₹5,000	10%
# Above ₹5,000	15%

marked_price = float(input("Enter marked price: "))
final_price = 0
if (marked_price < 1000):
    discount = (5/100)*marked_price
elif(marked_price >= 1000 and marked_price <= 5000):
    discount = (10/100)*marked_price
else:
    dsicount=(15/100)*marked_price

print("Final price after discount: ",marked_price - discount)
