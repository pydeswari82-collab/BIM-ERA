d = input("Enter door status: ")
c = input("Enter camera status: ")
a = input("Enter alarm status: ")
if d == "yes" and c == "yes" and a == "yes":
    print("Home Secure")
else:
    print("Security Warning")