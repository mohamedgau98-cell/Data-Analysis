#while True:
Total = int(input("Enter your Amount: "))
if Total > 100000:
        Discount = Total * 0.20
elif Total > 50000:
        Discount = Total * 0.10
else:   
        Discount = 0
Final_Amount = Total - Discount
print("Your Discount is: ", Discount)
print("Your Total Amount is: ",Final_Amount)
