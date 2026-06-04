List1 = ["Rock","Paper","Scissor"]
List2 = ["Rock","Paper","Scissor"]
while True:

    user1 = input("Enter choice: ")
    user2 = input("Enter choice: ")
    if user1==(List1[0]) and user2==(List2[0]):
        print("Score is 0%  For both users")
    elif user1==(List1[0]) and user2==(List2[1]):
        print("Score is  100% for user1")
    elif user1==(List1[0]) and user2==(List2[2]):
        print("Score is  100% for user1")    
    elif user1==(List1[1]) and user2==(List2[0]):
        print("Score is  100% for user2")
    elif user1==(List1[1]) and user2==(List2[1]):
        print("Score is  0% for both Users")
    elif user1==(List1[1]) and user2==(List2[2]):
        print("Score is  100% for user2")  
    elif user1==(List1[2]) and user2==(List2[0]):
        print("Score is  100% for user2")  
    elif user1==(List1[2]) and user2==(List2[1]):
        print("Score is  100% for user1")    
    elif user1==(List1[2]) and user2==(List2[2]):
        print("Score is  0% for both Users")
    else:
        print("Incorrect choice")