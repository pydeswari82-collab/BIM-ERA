idc = input("Enter ID card status: ")
fp = input("Enter fingerprint status: ")
al = int(input("Enter access level: "))
if idc == "yes" and fp == "yes" and al > 5:
    print("Access Granted")
else:
    print("Access Restricted")