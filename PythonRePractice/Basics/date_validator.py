day = int(input("Enter day: "))
month = int(input("Enter month: "))
year = int(input("Enter year: "))
is_leap_year = False
is_day_valid = False
is_month_valid = False

is_leap_year = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
is_month_valid = (month >=1) and (month < 13)

if (year > 0 and is_month_valid):
    if(month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month==10 or month == 12):
        if(day > 0 and day<=31 ):
            is_day_valid = True
    elif(month == 2  and is_leap_year):
        if(day > 0 and day <= 29):
            is_day_valid = True
    elif(month == 2 and not is_leap_year):
        if(day > 0 and day <= 28):
            is_day_valid = True
    elif(month == 4 or month == 6 or month == 9 or month == 11):
        if(day > 0 and day <= 30):
            is_day_valid = True

if(is_day_valid and is_month_valid):
    print("Date is valid")
else:
    print("Invalid date")