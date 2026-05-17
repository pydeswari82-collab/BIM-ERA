sub1 = int(input("Enter subject 1 marks: "))
sub2 = int(input("Enter subject 2 marks: "))
sub3 = int(input("Enter subject 3 marks: "))
total = sub1 + sub2 + sub3
if total >= 270:
    print("Topper")
elif total >= 180:
    print("Average")
else:
    print("Needs Improvement")