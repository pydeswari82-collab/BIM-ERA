temp = int(input("Enter temperature: "))
lower_limit = 20
upper_limit = 35
if temp > lower_limit and temp < upper_limit:
    print("Temperature is within safe range")
else:
    print("Temperature is not within safe range")