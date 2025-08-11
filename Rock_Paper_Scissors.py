# python zero to Genius – Rock Paper Scissors
import random
import time

# ---------- Pretty output helpers ----------
# Adds color to text using ANSI escape codes
def _color(text, code):
    return f"\033[{code}m{text}\033[0m"

# Different color helpers
def green(t):  return _color(t, "32")
def red(t):    return _color(t, "31")
def yellow(t): return _color(t, "33")
def cyan(t):   return _color(t, "36")
def bold(t):   return _color(t, "1")

# Prints a line of repeated characters for separation
def line(char="─", n=40):
    print(char * n)

# Emoji icons for each choice
EMOJI = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

# ---------- Game intro ----------
def game_intro():
    """Displays the welcome message and rules."""
    line("=")
    print(bold(cyan("🎮 WELCOME TO ROCK • PAPER • SCISSORS 🎮")))
    line("=")
    print(yellow("Rules:"))
    print(" - Rock smashes Scissors 🪨 > ✂️")
    print(" - Scissors cut Paper ✂️ > 📄")
    print(" - Paper covers Rock 📄 > 🪨")
    print(cyan("First, choose rock, paper, or scissors. The computer will do the same."))
    line("=")
    time.sleep(1)  # short pause for effect

# ---------- Game logic ----------
def get_choices():
    """Gets the player's choice and randomly selects the computer's choice."""
    options = ["rock", "paper", "scissors"]
    while True:  # Keep asking until valid input
        player_choice = input(cyan("Enter a choice (rock, paper, scissors): ")).strip().lower()
        if player_choice in options:
            break
        print(yellow("Oops! Please type exactly: rock, paper, or scissors."))

    computer_choice = random.choice(options)  # Random choice for computer
    return {"computer": computer_choice, "player": player_choice}

def check_win(player, computer):
    """Determines if the player wins, loses, or draws."""
    # Show the matchup nicely
    line()
    print(f"{bold('You chose')} {player} {EMOJI[player]}  |  "
          f"{bold('Computer chose')} {computer} {EMOJI[computer]}")
    line()

    if player == computer:
        return "draw", "It's a draw. Play again!"
    elif player == "rock":
        return ("win",  "Rock smashes scissors! You win.") if computer == "scissors" \
               else ("lose", "Paper covers rock! You lose.")
    elif player == "paper":
        return ("win",  "Paper covers rock! You win!") if computer == "rock" \
               else ("lose", "Scissors cut paper! You lose.")
    elif player == "scissors":
        return ("win",  "Scissors cut paper! You win!") if computer == "paper" \
               else ("lose", "Rock smashes scissors! You lose.")

def display_result(result_tuple):
    """Prints the result in color based on outcome."""
    outcome, message = result_tuple
    if outcome == "win":
        print(green(f"🏆 {message}"))
    elif outcome == "lose":
        print(red(f"❌ {message}"))
    else:
        print(yellow(f"🤝 {message}"))
    line()

# ---------- Run game ----------
# This loop allows the game to repeat until the user says "no"
while True:
    game_intro()  # Show intro each round
    choices = get_choices()  # Get player & computer choices
    display_result(check_win(choices["player"], choices["computer"]))  # Show results

    # Ask player if they want to play again
    play_again = input(cyan("Do you want to play again? (yes/no): ")).strip().lower()
    if play_again != "yes":
        print(green("Thanks for playing! 👋"))
        break  # Exit the loop (and game)
