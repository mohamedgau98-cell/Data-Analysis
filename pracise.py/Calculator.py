while True:
    print("1. addition")
    print("2.substraction")
    print("3.multiplication")
    print("4.division")
    print("5.exist")
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    choice = int(input("Enter your choice: "))
    if choice==1:
        print("Addition = ",number1+number2)
    elif choice==2:
        print("Subtraction = ",number1-number2)
    elif choice==3:
        print("Multiplication = ",number1*number2)
    elif choice==4:
        print("Division = ",number1/number2)
    elif choice==5:
        break
    else:
        print("Invalid choice")
