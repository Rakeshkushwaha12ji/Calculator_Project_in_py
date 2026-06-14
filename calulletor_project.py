while True:
    print("\n'''calculator'''")
    
    num1=float(input("enter first number:"))
    num2=float(input("enter second number:"))
    
    print("1.Add")
    print("2.subtract")
    print("3.multiply")
    print("4.Divide")
    print("5.exit")
    
    choice=input("enter choice")
    if choice=="1":
        print("Answer=",num1+num2)
    elif choice=="2":
        print("Answer=",num1-num2)
    elif choice=="3":
        print("Answer=",num1*num2)
    elif choice=="4":
        if num2==0:
            print("division by zero not posible")
        else:
            print("Answer=",num1/num2)
    elif choice=="5":
        print("Calculator closed")
        break
    else:
        print("invalid choice")