age = int(input("Enter age: "))
weight = int(input("Enter weight: "))
height = float(input("Enter height: "))
if age > 18 and weight > 50 and height > 5.5:
    print("Fitness Category A")
elif age > 18 and weight > 50:
    print("Fitness Category B")
else:
    print("Basic Category")