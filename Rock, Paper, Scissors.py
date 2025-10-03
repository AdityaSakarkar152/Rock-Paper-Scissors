import random

def get_computer_choice():
    """Generates a random choice for the computer."""
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    """Determines the winner based on the game rules."""
    
    if player_choice == computer_choice:
        return "It's a tie!"
    
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        return "You win! 🎉"
    
    else:
        return "You lose! 😢"

def play_game():
    """The main function to run the Rock, Paper, Scissors game."""
    print("--- Rock, Paper, Scissors ---")
    
    while True:
        player_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
        if player_choice in ["rock", "paper", "scissors"]:
            break
        else:
            print("Invalid choice. Please enter 'rock', 'paper', or 'scissors'.")

    computer_choice = get_computer_choice()

    print(f"\nYou chose: {player_choice.capitalize()}")
    print(f"Computer chose: {computer_choice.capitalize()}")

    result = determine_winner(player_choice, computer_choice)
    print(f"\n{result}")

if __name__ == "__main__":
    play_game()
    
    while input("\nPlay again? (y/n): ").lower() == 'y':
        play_game()
    print("Thanks for playing! 👋")
