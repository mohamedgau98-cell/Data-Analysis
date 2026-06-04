Word = ["Ally", "Juma", "John","Anna"]
while True:
    word = input("Enter Your name: ")
    if word in Word:
       print("Correct")
       break
    else:
        print("Invalid input")