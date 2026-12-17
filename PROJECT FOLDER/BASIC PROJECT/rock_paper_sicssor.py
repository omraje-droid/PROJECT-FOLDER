import random 

choose = ["rock","paper","scissor"]

while True:
    user = input("Enter your choice (rock/paper/scissor) :")
    d =random.choice(choose)

    if user not in choose :
        print("Invalid")
        continue
    elif user == "rock" and d == "paper":
        print("You will win 🥳")
    
    elif user == "scissor" and d == "paper":
        print("You will win 🥳")
    
    elif user == "rock" and d == "scissor":
        print("You will win 🥳")

    elif user == d:
         print("Game is draw 😒")

    elif user == "exist":
        print("Game has stop 😑")
        break
    else:
        print("computer win game 😁😀")
   