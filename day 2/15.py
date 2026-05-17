amount = int(input("Enter purchase amount: "))
coupon = input("Enter coupon availability: ")
member = input("Enter premium membership: ")
if amount > 10000 and coupon == "yes" and member == "yes":
    print("Maximum Discount")
elif amount > 5000 and (coupon == "yes" or member == "yes"):
    print("Medium Discount")
else:
    print("No Discount")