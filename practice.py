import random

choices = ["stone", "paper", "scissors"]

user = input("Enter your choice: ").lower()

computer = random.choice(choices)

print("You chose:", user)
print("Computer chose:", computer)

if user == computer:
    print("Result: Draw")
elif (user == "stone" and computer == "scissors") or \
     (user == "scissors" and computer == "paper") or \
     (user == "paper" and computer == "stone"):
    print("Result: You Win")
else:
    print("Result: You Lose")