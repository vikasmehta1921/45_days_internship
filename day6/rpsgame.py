import random

choices = ["rock", "paper", "scissor"]

user_score = 0
computer_score = 0

while True:
    computer = random.choice(choices)

    user = input("\nEnter rock, paper, scissor or quit: ").lower()

    if user == "quit":
        break

    if user not in choices:
        print("Invalid input!")
        continue

    print("Computer chose:", computer)

    # Draw
    if user == computer:
        print("It's a draw!")
        user_score += 1
        computer_score += 1

    # User wins
    elif (
        (user == "rock" and computer == "scissor") or
        (user == "paper" and computer == "rock") or
        (user == "scissor" and computer == "paper")
    ):
        print("You win!")
        user_score += 2
        computer_score -= 1

    # Computer wins
    else:
        print("Computer wins!")
        user_score -= 1
        computer_score += 2

    print("\nScore Board")
    print("You:", user_score)
    print("Computer:", computer_score)

print("\nFinal Score")
print("You:", user_score)
print("Computer:", computer_score)
print("Game Over!")