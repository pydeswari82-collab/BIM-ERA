age = int(input("Enter Age : "))
experience = int(input("Enter Experience : "))
salary = int(input("Enter Salary : "))
if age > 25 and experience > 5 and salary > 50000:
    print("Eligible for Promotion")
else:
    print("Not Eligible")