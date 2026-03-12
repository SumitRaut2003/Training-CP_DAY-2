phy = int( input("Enter marks of physics : "))
maths = int(input("Enter marks of maths : "))
chem = int(input("Enter marks of chemistry : "))

total = phy + maths + chem
percentage = total /3.0
if percentage>=60:
    print("Result is Passed ", percentage)
else: 
    print("Result is failed ",percentage)