import random

print("DICE ROLL GAME")

while True:
    user = input("\nPress r to roll dice or q to quit: ").lower()

    if user == "r":
        dice = random.randint(1, 6)
        print("Dice rolled:", dice)

    elif user == "q":
        print("Game exited. Bye!")
        break

    else:
        print("Invalid input, please press r or q")
