price_per_movie = 5000
Age= int(input("Enter your age: "))
Movies = int(input("Enter total number of movies you want: "))
if Age >=0 and Age<=3:
    print("Free")
elif Age>3 and Age <= 18 and Movies> 5:
    Total_price = Movies*price_per_movie
    discount = 20
    print("Total price",Total_price)
    print("Total price with discount= ",Total_price - (Total_price)*0.2)
elif Age >18 and Movies >=5:
    Total_price = Movies*price_per_movie
    discount = 20
    print("Total price",Total_price)
    print("Total price with discount= ",Total_price - (Total_price)*0.2)
else:
    print("Total price= ",Movies*price_per_movie)
    
 