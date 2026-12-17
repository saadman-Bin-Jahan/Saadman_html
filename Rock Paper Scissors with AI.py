


import random

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    class Fore:
        RED = GREEN = YELLOW = CYAN = WHITE = ""

    class Style:
        RESET_ALL = ""


choices = ["rock", "paper", "scissors"]

player_score = 0
ai_score = 0
ties = 0

player_history = []
round_number = 0



def get_counter(move):
    """Return the move that beats the given move."""

    counter_moves = {
        "rock": "paper",
        "paper": "scissors",
        "scissors": "rock"
    }

    return counter_moves[move]


def ai_move():

    if not player_history:
        return random.choice(choices)

    predicted_move = None

  
    if len(player_history) >= 2:

        last_move = player_history[-1]

        next_moves = []

        for i in range(len(player_history) - 1):

            if player_history[i] == last_move:
                next_moves.append(player_history[i + 1])

        if next_moves:
            counts = {
                move: next_moves.count(move)
                for move in choices
            }

            highest = max(counts.values())

            predicted_move = random.choice([
                move for move in choices
                if counts[move] == highest
            ])

    if predicted_move is None:

        counts = {
            move: player_history.count(move)
            for move in choices
        }

        highest = max(counts.values())

        predicted_move = random.choice([
            move for move in choices
            if counts[move] == highest
        ])

    return get_counter(predicted_move)



def determine_winner(player, computer):

    if player == computer:
        return "tie"

    winning_combinations = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if winning_combinations[player] == computer:
        return "player"

    return "ai"



def show_score():

    print(Fore.CYAN + "\n---------- SCOREBOARD ----------")
    print(f"Player: {player_score}")
    print(f"AI:     {ai_score}")
    print(f"Ties:   {ties}")
    print("--------------------------------")



def main():

    global player_score, ai_score, ties, round_number

    print(Fore.CYAN + "=" * 42)
    print("       ROCK PAPER SCISSORS")
    print("              VS AI")
    print("=" * 42)

    print(Fore.YELLOW + "\nWelcome to the game!")
    print("The AI learns from your previous moves.")
    print("\nRules:")
    print("1. Rock beats Scissors.")
    print("2. Scissors beats Paper.")
    print("3. Paper beats Rock.")
    print("\nType rock, paper, scissors or quit.")

    while True:

        player = input(
            Fore.GREEN + "\nYour move: "
        ).strip().lower()

        if player in ["quit", "exit", "q"]:
            break

        if player not in choices:
            print(Fore.RED + "Invalid move! Try again.")
            continue

        round_number += 1

        computer = ai_move()

        print(Fore.YELLOW + f"\nRound {round_number}")
        print(f"You chose: {player.title()}")
        print(f"AI chose:  {computer.title()}")

        result = determine_winner(player, computer)

        if result == "player":

            player_score += 1

            print(Fore.GREEN + "\nYou win this round!")

        elif result == "ai":

            ai_score += 1

            print(Fore.RED + "\nAI wins this round!")

        else:

            ties += 1

            print(Fore.YELLOW + "\nIt's a tie!")

        player_history.append(player)

        show_score()


    print(Fore.CYAN + "\n========== GAME OVER ==========")

    if player_score > ai_score:
        print(Fore.GREEN + "Congratulations! You defeated the AI!")

    elif ai_score > player_score:
        print(Fore.RED + "The AI wins! Better luck next time!")

    else:
        print(Fore.YELLOW + "The game ends in a draw!")

    print(f"\nTotal rounds: {round_number}")

    show_score()

    print(Fore.CYAN + "\nThanks for playing!")



if __name__ == "__main__":
    main()
