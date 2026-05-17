temperature = int(input("Enter temperature: "))
wind = int(input("Enter wind speed: "))
rain = input("Enter rain status (yes/no): ")
if temperature > 40 and wind > 50 and rain == "no":
    print("Heat Alert")
elif wind > 50 and rain == "yes":
    print("Storm Alert")
else:
    print("Normal Weather")amount = int(input("Enter purchase amount: "))
