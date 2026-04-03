
import random

number = random.randint(0, 9)
max_attempts = 3
iterate = 0 


while iterate < max_attempts:
    choice = int(input("Enter a choice between 0 and 9 "))
    iterate += 1 

    if choice == number:
        print("You won  ")
        break
    else:
        print("You lose")
      

if choice := number:
    print("The correct number was (choice)")
