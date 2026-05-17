pin = int(input("Enter PIN: "))
face = input("Enter face detection status: ")
fingerprint = input("Enter fingerprint status: ")
if pin == 1234 and face == "yes" and fingerprint == "yes":
    print("Mobile Unlocked")
else:
    print("Access Denied")