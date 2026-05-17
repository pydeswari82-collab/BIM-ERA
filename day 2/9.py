rooms = int(input("Enter number of rooms: "))
days = int(input("Enter number of days: "))
budget = int(input("Enter budget: "))
if rooms >= 2 and days >= 3 and budget > 50000:
    print("Luxury Booking")
elif rooms >= 1 and days >= 2 and budget > 20000:
    print("Standard Booking")
else:
    print("Budget Booking")