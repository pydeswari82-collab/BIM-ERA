degree = input("Enter degree availability: ")
experience = int(input("Enter experience: "))
age = int(input("Enter age: "))

if degree == "yes" and experience >= 2 and age > 21:
    print("Eligible for Interview")
else:
    print("Not Eligible")