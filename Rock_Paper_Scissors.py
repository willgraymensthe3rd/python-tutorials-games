# python zero to Genius – Rock Paper Scissors
import random
import time

# ---------- Pretty output helpers ----------
def _color(text, code):
    return f"\033[{code}m{text}\033[0m"

def green(t):  return _color(t, "32")
def red(t):    return _color(t, "31")
def yellow(t): return _color(t, "33")
def cyan(t):   return _color(t, "36")
def bold(t):   return _color(t, "1")

def line(char="─", n=40):
    print(char * n)

EMOJI = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}

# ---------- Game intro ----------
def game_intro():
    line("=")
    print(bold(cyan("🎮 WELCOME TO ROCK • PAPER • SCISSORS 🎮")))
    line("=")
    print(yellow("Rules:"))
    print(" - Rock smashes Scissors 🪨 > ✂️")
    print(" - Scissors cut Paper ✂️ > 📄")
    print(" - Paper covers Rock 📄 > 🪨")
    print(cyan(".First, choose rock, paper, or scissors. The computer will do the same."))
    line("=")
    time.sleep(1)  # short pause for effect

# ---------- Game logic ----------
def get_choices():
    options = ["rock", "paper", "scissors"]
    while True:
        player_choice = input(cyan("Enter a choice (rock, paper, scissors): ")).strip().lower()
        if player_choice in options:
            break
        print(yellow("Oops! Please type exactly: rock, paper, or scissors."))

    computer_choice = random.choice(options)
    return {"computer": computer_choice, "player": player_choice}

def check_win(player, computer):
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
    outcome, message = result_tuple
    if outcome == "win":
        print(green(f"🏆 {message}"))
    elif outcome == "lose":
        print(red(f"❌ {message}"))
    else:
        print(yellow(f"🤝 {message}"))
    line()

# ---------- Run game ----------
game_intro()
choices = get_choices()
display_result(check_win(choices["player"], choices["computer"]))

# ======================================================================
# NOTES & SCRATCHPAD (kept for reference – these do NOT run)
# ----------------------------------------------------------------------
# [Old commented examples go here...]
# ======================================================================
