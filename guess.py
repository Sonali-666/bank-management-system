import random
number=random.randint(1,100)
guess=None
attempts=0
print("Guess the number between 1 and 100!")
while guess!=number:
    guess=int(input("Enter your guess:"))
    attempts += 1

    if guess<number:
        print("To Low! try again")
    elif guess>number:
        print("To high! Try again")
    else:
        print(f"Correct! The number was: {number}")
        print(f"You gussed it in {attempts} attempts")
        
