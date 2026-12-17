import random

a =random.randint(1,10)
i = 1
while i<=3:
    num = int(input("Enter number to guess:"))
    if num ==a :
        print("Your guess is correct\n")
        break
    elif num > a:
        print("Search low value\n")
    elif num < a:
        print("Search high value\n")
    else:
        print("Your guess is not correct\n")
    i+=1
  