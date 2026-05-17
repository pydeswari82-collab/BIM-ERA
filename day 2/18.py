b = int(input("Enter budget: "))
r = int(input("Enter RAM: "))
s = int(input("Enter storage: "))
if b > 100000 and r >= 16 and s >= 512:
    print("Gaming Laptop")
elif b > 50000 and r >= 8 and s >= 256:
    print("Office Laptop")
else:
    print("Basic Laptop")