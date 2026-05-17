s = int(input("Enter speed: "))
d = int(input("Enter data usage: "))
r = int(input("Enter remaining days: "))
if s > 100 and d > 500 and r > 20:
    print("Premium Plan")
elif s > 50 and d > 200 and r > 10:
    print("Standard Plan")
else:
    print("Basic Plan")