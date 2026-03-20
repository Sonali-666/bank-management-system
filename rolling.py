#Dice rolling simulator
import random
while True:
    print("\nRolling the Dice...")
    print("You got:",random.randint(1,6))
    choice=input("Roll again? (yes/no):").lower()
    if choice !='yes':
        break
