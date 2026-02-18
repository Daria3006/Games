class Game:
    def __init__(self, word: list[str]):
        self.word = word
        self.guess = ['_']*len(word)
        self.stage = -1
        self.art = ''

    def search(self, letter, art) -> bool:
        ok = False
        for i in range(len(self.word)):
            if letter == self.word[i]:
                self.guess[i] = letter
                ok = True
        if not ok:
            self.stage += 1
            self.art = art[self.stage]

        return ok

    def play(self, i, used_letters, art):

        print("Round ")
        print(self.art)
        print(' '.join(self.guess))
        print("Used letters:", ' '.join(used_letters))

        letter = ' '
        while letter == ' ':
            letter = input("Enter your guess: ")
            if 'a' <= letter <= 'z' and letter not in used_letters and len(list(letter)) == 1:
                used_letters.append(letter)
                break
            print("Enter valid character!\n")
            letter = ' '

        if self.search(letter, art):
            print("Goog guess!\n")
        else:
            print("Wrong guess!\n")
        i += 1

