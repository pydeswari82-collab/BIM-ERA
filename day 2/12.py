helmet = input("Enter helmet status: ")
license = input("Enter license status: ")
speed = int(input("Enter speed: "))
if helmet == "yes" and license == "yes" and speed < 80:
    print("No Fine")
elif speed >= 80:
    print("Heavy Fine")
else:
    print("Normal Fine")