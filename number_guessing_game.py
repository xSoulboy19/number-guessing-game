"""
CMPSC 132 - Final project
Project: Number Guessing Game
Author: Ahmed Alabiadh
Date: 4/28/2026

Description:
    A terminal-based number guessing game where the computer generates a random
    number and the player tries to guess it, receiving "Too High" or "Too Low"
    feedback after each attempt.
"""


import random 

# --------------------------
#      Helper functions
# --------------------------

def select_difficulty():
    """Prompt the player to choose difficulty and returns max attempts """

    print("\nChoose difficulty:")
    print("1. Easy    unlimited attempts")
    print("2. Medium  10 attempts")
    print("3. Hard    5 attempts")

    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice == "1":
            return None
        elif choice == "2":
            return 10
        elif choice == "3":
            return 5
        else:
            print("Invalid choice! Please enter 1, 2 or 3.")


def get_player_guess(attempt, max_attempts):
    """Prompts the player to return a valid guess between 1 and 100.
       Displays attempts number and remaining attempts if limited. """
    
    attempts_info = ""
    if max_attempts is not None:
        remaining = max_attempts - attempt 
        attempts_info = f" ({remaining} attempts remaining)"

    while True:
        try:
            guess = int(input(f"\nAttempt {attempt}{attempts_info} - Guess a number between 1 and 100: "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Please enter a number within the range 1 and 100.")

        except ValueError:
            print("Invalid input! Please enter a valid whole number.")


def feedback(guess, target):
    """Compare guess to target number and give feedback"""

    if guess < target:
        print("Too Low! Try a higher number.")
        return False
    elif guess > target:
        print("Too High! Try a lower number.")
        return False
    else:
        return True

def result(won, target, attempts):
    """Displays the final result of the game including the number of attempts."""

    print("\n" + "=" * 40)

    if won:
        print("Congratulations! You guessed the number!")
    else:
        print("Game over! you used all your attempts.")

    print(f"The correct number was {target}.")
    print(f"Total guesses: {attempts}")
    print("=" * 40)

def run_game():
    """Runs one complete round of the game"""

    target = random.randint(1,100)
    max_attempts = select_difficulty()

    print("\nI picked a number between 1 and 100. Try to guess it!")
    attempt = 0
    won = False

    while (max_attempts is None or attempt < max_attempts) and not won:
    
        guess = get_player_guess(attempt + 1, max_attempts)
        attempt += 1
        won = feedback(guess,target)

    result(won, target, attempt)
    return won
        

def replay():
    """Asks the user if they want to replay."""

    while True:
        answer = input("\nPlay again? (yes/no): ").strip().lower()

        if answer == "yes" or answer == "y":
            return True
        elif answer == "no" or answer == "n":
            return False
        else:
            print("please type yes or no.")


# --------------------------
#      Main function
# --------------------------

def main():
    """Main function that controls the game loop"""

    print("=" * 40)
    print("     Welcome to Number Guessing Game!")
    print("=" * 40)

    wins = 0
    losses = 0
    rounds = 0
    playing = True

    while playing:
        results = run_game()
        rounds += 1
        
        if results: 
            wins += 1
        else:
            losses += 1
        
        print(f"\nSession stats: Rounds: {rounds} | Wins: {wins} | Losses: {losses}")

        playing = replay()
    
    print("\nThanks for playing! Goodbye!")

if __name__ == "__main__":
    main()