correct_pin = 1234.
attempts = 3
while attempts > 0:
    pin = int(input("Enter your PIN: "))
    if pin == correct_pin:
        print("Access granted")
        print("Add balance")
        break
    else:
        attempts -= 1
        print("Incorrect PIN. Attempts left: ", attempts)
if attempts == 0:
    print("Access denied. Please contact your bank.")