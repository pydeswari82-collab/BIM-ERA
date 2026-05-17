sal = int(input("Enter salary: "))
cs = int(input("Enter credit score: "))
exp = int(input("Enter experience: "))
if sal > 50000 and cs > 750 and exp > 3:
    print("Loan Approved")
elif sal > 30000 and cs > 650 and exp > 2:
    print("Loan Under Review")
else:
    print("Loan Rejected")