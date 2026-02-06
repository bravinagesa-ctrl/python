no=int(input("enter the number"))
if no % 2==0:
    print(f"{no} is even number")
else:
    print(f"{no} is odd number")

 # create a script that checks the largest number
no1=int(input("enter the number 1"))
no2=int(input("enter the number 2"))
no3=int(input("enter the number 3"))
if no1>no2 and no1>no3:
    print(f"{no1} is grater than {no2} and {no3}")
elif no2>no1 and no3:
    print(f"{no2} is grater than {no1} and {no3}")
elif no3>no1 and no3>no2:
    print(f"{no3} is grater than {no2} and {no1}")
else:
    print("All are same")