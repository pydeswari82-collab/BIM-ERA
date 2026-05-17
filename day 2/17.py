sp = int(input("Enter speed score: "))
fit = int(input("Enter fitness score: "))
dis = int(input("Enter discipline score: "))
if sp > 80 and fit > 80 and dis > 80:
    print("Selected")
elif sp > 60 and fit > 60 and dis > 60:
    print("Waiting List")
else:
    print("Rejected")