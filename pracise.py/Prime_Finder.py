while True:
    Number= int(input("Enter number: "))
    prime = True
    for i in range(2,Number):
    
        if Number% i ==0:
            prime= False
    if prime and i > 1:
        print("Is prime number")
    else:
     print("Not prime number")


    