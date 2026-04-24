import random
choices = ["stone", "paper", "scissors"]
user = input("Enter your choice (stone/paper/scissors): ").lower()
computer = random.choice(choices)
print("Computer chose:", computer)
if user == computer:
    print("It's a tie!")
elif (user == "stone" and computer == "scissors") or \
     (user == "paper" and computer == "stone") or \
     (user == "scissors" and computer == "paper"):
    print("You win!")
elif user in choices:
    print("Computer wins!")
else:
    print("Invalid input! Please choose stone, paper, or scissors.")