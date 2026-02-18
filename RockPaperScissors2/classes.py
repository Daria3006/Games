from repository import save_to_file


class RockPaperScissors:
    def __init__(self, choice, art):
        self.choice = choice
        self.art = art

    def compare(self, other) -> bool:
        ok = True
        if self.choice == 1 and other.choice == 2:
            ok = False
        elif self.choice == 2 and other.choice == 3:
            ok = False
        elif self.choice == 3 and other.choice == 1:
            ok = False
        return ok

    def __eq__(self, other):
        return self.choice == other.choice

class HighscoreTable:
    def __init__(self, name: str, score: int):
        self.name = name
        self.score = int(score)
        
    def add_high_score(self, entry_list):
        entry_list.append(self)
        save_to_file('highscore_table.txt', entry_list)

    def __gt__(self, other):
        return self.score > other.score


class Data:
    def __init__(self):
        self.data = []

    def __len__(self):
        return len(self.data)

    def append(self, value):
         self.data.append(value)

    def __repr__(self):
        sorted_entries = sorted(self.data, key=lambda a: a.score, reverse=True)
        sorted_entries = [f"{entry.name}, {entry.score}" for entry in sorted_entries]
        return '\n'.join(sorted_entries)


def read_highscores(filename, entry_list):
    with open(filename, 'r') as file:
        i = 0
        for line in file:
            name, score = line.strip().split(": ")
            entry = HighscoreTable(name, int(score))
            entry_list.append(entry)
            i += 1
    return entry_list

