attendance = int(input("Enter attendance percentage: "))
marks = int(input("Enter marks: "))
if attendance >= 75 and marks >= 35:
    print("Eligible")
else:
    print("Not Eligible")