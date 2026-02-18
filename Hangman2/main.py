import random

from Hangman2.classes import Game
from Hangman2.repository import read_from_file, read_art


def menu():
    return """
    - Welcome to hangman -
    1. Play game
    0. Exit
    """


def main():
    while True:
        print(menu())
        option = -1
        while option == -1:
            try:
                option = int(input("Enter an option: "))
                if 0 <= option <= 1:
                    break
                print("Enter valid option!\n")
            except ValueError:
                print("Enter valid option!\n")

        if option == 1:
            words = read_from_file('words.txt')
            word = words[random.randint(0, len(words))]
            word = list(word)
            word.pop()

            art = read_art('hangman.txt')

            game = Game(word)

            used_letters = []
            i = 1
            while game.stage != 8:

                game.play(i, used_letters, art)

                if game.word == game.guess:
                    print(''.join(game.guess))
                    print("Congratulations! You won!")
                    break

            if game.word == game.guess:
                continue
            else:
                print(game.art)
                print("You lost!\n")


        elif option == 0:
            break


main()
