#write a python program where the computer chooese a random number between 1-100 and you have to guess it
import random
number=random.randint(1,100)
guess=None
attempts=0
print("Guess the number between 1 and 100")
while guess!=number:
    guess=int(input("Enter a number to guess"))
    attempts +=1

    if guess<number:
        print("To Low! Try again")
    elif guess>number:
        print("To High! Try again")
    else:
        print(f"Correct! The number was {number}")
        print(f"You guessed the number in {attempts} attempts")
