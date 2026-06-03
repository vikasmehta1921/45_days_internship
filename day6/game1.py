import random

options = ["rock", "paper", "scissor"]

print("Rock, Paper, Scissor Game")
print("Enter rock, paper, or scissor. Type 'quit' to exit.")

while True:
    player_choice = input("Your choice: ").strip().lower()
    if player_choice == "quit":
        print("Thanks for playing!")
        break
    if player_choice not in options:
        print("Invalid choice. Please choose rock, paper, or scissor.")
        continue

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    if player_choice == computer_choice:
        print("It's a tie!")
    elif (
        (player_choice == "rock" and computer_choice == "scissor") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissor" and computer_choice == "paper")
    ):
        print("You win!")
    else:
        print("Computer wins!")
    print()