days = int(input("Enter remaining days: "))
progress = int(input("Enter project progress percentage: "))
if days > 0 and progress >= 80:
    print("Project meet the deadline")
else:
    print("Project not meets the deadline")