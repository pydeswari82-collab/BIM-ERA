maths = int(input("Enter maths marks: "))
science = int(input("Enter science marks: "))
english = int(input("Enter english marks: "))
if maths >= 75 and science >= 75 and english >= 75:
    print("Distinction")
elif maths >= 35 and science >= 35 and english >= 35:
    print("Pass")
else:
    print("Fail")