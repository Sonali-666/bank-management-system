import random
choices=["rock","paper","scissors"]
user=input("Enter your choice(rock,paper,scissors):").lower()
computer=random.choice(choices)
print("computer chose:",computer)
if user == computer:
    print("Its a tie!")
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("You win")
else:
    print("Computer win")
    
