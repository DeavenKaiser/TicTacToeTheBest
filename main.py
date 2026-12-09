# Rock, Paper, Scissors
# Author:      Deaven Kaiser
# Version:     1.0.0
# License:     MIT, see LICENSE
# Description: Play Rock, Paper, Scissors against the computer in the
#              terminal. Ties are replayed, and the score carries across rounds.

# Imports
import random

# Global constants
ROCK = 1
PAPER = 2
SCISSORS = 3

TIE = 0
COMPUTER_WINS = 1
PLAYER_WINS = 2

# The choiceString function accepts a choice number as an argument
# and returns that choice as a string.
def choiceString(choice):
    if choice == ROCK:
        return "rock"
    elif choice == PAPER:
        return "paper"
    else:
        return "scissors"

# The rockPaperScissors function accepts the computer's choice and the
# player's choice as arguments and returns TIE, COMPUTER_WINS, or
# PLAYER_WINS.
def rockPaperScissors(computer, player):
    if computer == player:
        return TIE

    if computer == ROCK:
        if player == PAPER:
            return PLAYER_WINS
        else:  # Only scissors is left
            return COMPUTER_WINS
    elif computer == PAPER:
        if player == SCISSORS:
            return PLAYER_WINS
        else:  # Only rock is left
            return COMPUTER_WINS
    else:  # The computer chose scissors.
        if player == ROCK:
            return PLAYER_WINS
        else:  # Only paper is left
            return COMPUTER_WINS

# The playAgain function asks whether the user wants another round
# and returns True or False.
def playAgain():
    while True:
        answer = input("Play again? (Y/N): ")

        if answer.upper() == "Y":
            return True
        elif answer.upper() == "N":
            return False
        else:
            print("Please enter Y or N.")

# Gets the player's choice from the user and returns it as an integer.
# It does not return until the user enters a valid choice.
def getPlayerChoice():
    while True:
        answer = input("Enter 1 for rock, 2 for paper, 3 for scissors: ")

        if answer == "1" or answer == "2" or answer == "3":
            return int(answer)
        else:
            print("Please enter 1, 2 or 3.")

# The updateScore function accepts the round's result and both score
# totals as arguments and returns both totals, updated.
def updateScore(result, playerWins, computerWins):
    if result == PLAYER_WINS:
        playerWins += 1
    else:  # Ties never reach this function, computer won.
        computerWins += 1

    return playerWins, computerWins


# The main function controls the program.
def main():
    # Local variables
    playerWins = 0
    computerWins = 0
    keepPlaying = True

    # Program introduction
    print("Rock, Paper, Scissors")
    print("---------------------")
    print("")

    while keepPlaying:
        result = TIE

        # A tie is not a round. Keep replaying until somebody wins.
        while result == TIE:
            computer = random.randint(ROCK, SCISSORS)
            player = getPlayerChoice()

            print("Computer chose", choiceString(computer))
            print("You chose", choiceString(player))

            result = rockPaperScissors(computer, player)

            if result == TIE:
                print("A tie. Play the round again.")
                print("")

        # Announce the round.
        if result == PLAYER_WINS:
            print("You win the round.")
        else:
            print("The computer wins the round.")

        # Catch both values that updateScore returns.
        playerWins, computerWins = updateScore(result, playerWins, computerWins)
        print(f"Score: you {playerWins}, computer {computerWins}")
        print("")

        keepPlaying = playAgain()

    # Final tally.
    print("")
    print(f"Final score: you {playerWins}, computer {computerWins}")

    if playerWins > computerWins:
        print("You finished ahead.")
    elif computerWins > playerWins:
        print("The computer finished ahead.")
    else:
        print("You finished even.")


# Run main only when this file is the one being run, not when it is imported.
if __name__ == "__main__":
    main()