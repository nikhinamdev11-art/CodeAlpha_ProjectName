# Task 4: Rock Paper Scissors
import random

choices = ["rock", "paper", "scissors"]

while True:
    user = input("Choose rock, paper, or scissors: ").lower()
    computer = random.choice(choices)

    print("Computer:", computer)

    if user == computer:
        print("Tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")
    else:
        print("You Lose!")

    if input("Play again? (y/n): ").lower() != "y":
        break
