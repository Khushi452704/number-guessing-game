
#number guessing game
import random
num = random.randint(1, 10)
chances=0
while chances<3:
    user=int(input("Enter number (1-10) to guess : "))
    if user==num:
        print("Congratulation you win!.....")
        break
    else:
        print("Oops! try again....")
    chances+=1
if chances==3:
    print("Game over! No chances left.")