choice=int(input("\n 1.Add \n 2.Substract \3.Divide \n 4.Multiply \n"))
    
a=int(input("enter a number value:"))
b=int(input("enter a number value:"))
if choice == 1:
    print(a+b)
elif choice == 2:
    print(a-b)
elif choice == 3:
    print(a/b)
elif choice == 4:
    print(a*b)
else:
    print("you entered a wrong number")
          