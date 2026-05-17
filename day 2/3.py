username = input("Enter username: ")
password = input("Enter password: ")
otp = int(input("Enter OTP: "))

if username == "pydi" and password == "123" and otp == 1234:
    print("Login Successful")
else:
    print("Invalid Credentials")