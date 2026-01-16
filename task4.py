import random

def play_game():
    user_score = 0
    computer_score = 0

    while True:
        print("\n--- Rock Paper Scissors Game ---")
        user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
        options = ["rock", "paper", "scissors"]

        if user_choice not in options:
            print("Invalid choice! Please try again.")
            continue

        computer_choice = random.choice(options)
        print(f"You chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        # Game logic
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "scissors" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "rock"):
            print("You win this round!")
            user_score += 1
        else:
            print("Computer wins this round!")
            computer_score += 1

        # Show scores
        print(f"Score -> You: {user_score} | Computer: {computer_score}")

        # Play again option
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("\nFinal Score -> You:", user_score, "| Computer:", computer_score)
            print("Thanks for playing! Goodbye 👋")
            break

# Run the game
play_game()
