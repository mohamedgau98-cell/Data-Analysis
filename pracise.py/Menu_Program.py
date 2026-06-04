while True:
    print("0.Add money" '\n'"1.Send money " '\n'"2.Check Balance" '\n'"3.Exit")
    choice = int(input("Enter your choice: "))
    if choice == 0:
        amount = float(input("Enter the amount to add: "))
        print("Amount added: ", amount)
    elif choice == 1:
        recipient = input("Enter the recipient's name: ")
        amount = float(input("Enter the amount to send: "))
        print(f"Sent {amount} to {recipient}")
    elif choice == 2:
        print("Your balance is: 1000")
    elif choice == 3:
        print("Exiting the program. Goodbye!")
        break