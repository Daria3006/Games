from RockPaperScissors2.classes import RockPaperScissors, HighscoreTable, read_highscores, Data
import random
from repository import read_from_file


def menu():
    print("""
    - Welcome to rock, paper, scissors -
    1. Play game
    2. Display highscores
    0. Exit game
    """)


def choose():
    print("""
    1. Rock
    2. Paper
    3. Scissors
    """)


def print_choice(choice: int):
    if choice == 1:
        print("Rock")
    elif choice == 2:
        print("Paper")
    elif choice == 3:
        print("Scissors")


def main():
    while True:
        menu()

        art_list = read_from_file('rock_paper_scissors.txt')

        entry_list = Data()
        entry_list = read_highscores('highscore_table.txt', entry_list)

        ok = False
        option = -1
        while not ok:
            option = int(input("Enter an option: "))
            if 0 <= option <= 3:
                break
            print("Enter valid option! \n")

        if option == 1:
            while True:

                win = True
                i = 1
                score = 0

                while win:

                    choose()

                    choice = 0
                    ok = False
                    while not ok:
                        try:
                            choice = int(input("Enter your choice: "))
                            if 1 <= choice <= 3:
                                ok = True
                            else:
                                print("Enter valid option! \n")
                        except ValueError:
                            print("Enter valid option! \n")

                    player = RockPaperScissors(choice, art_list[choice-1])

                    choice = random.randint(1, 3)
                    computer = RockPaperScissors(choice, art_list[choice+2])

                    print("Round ", i)
                    print("Your choice is: ", end=' ')
                    print_choice(player.choice)
                    print(player.art)

                    print("Computer choice is: ", end=' ')
                    print_choice(computer.choice)
                    print(computer.art)

                    if player == computer:
                        print("Tie! \n")
                        i += 1
                    elif player.compare(computer):
                        print("You won! \n")
                        i += 1
                        score += 1
                        print("Your score is: ", score)
                    else:
                        print("You lost! \n")
                        win = False

                print("""
                Do you want to save you score?
                1. Yes
                2. No
                """)
                option2 = 0
                while option2 == 0:
                    try:
                        option2 = int(input("Enter an option: "))
                        if option2 != 1 and option2 != 2:
                            print("Enter valid option!\n")
                            option2 = 0
                        else:
                            break
                    except ValueError:
                        print("Enter valid option! \n")

                if option2 == 1:
                    name = input("Enter your name: ")
                    entry = HighscoreTable(name, score)
                    entry.add_high_score(entry_list)

                break

        if option == 2:
            print(entry_list)

        if option == 0:
            break


main()
