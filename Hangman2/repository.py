def read_art(filename) -> list[str]:
    with open (filename, 'r') as file:
        art = []
        lines = []
        first = True
        for line in file:
            if first:
                lines.append(''.join(line))
                first = False
            elif line!='\n':
                lines.append(''.join(line))

        for i in range(9):
            lines_copy = lines[i*13:(i+1)*13]
            art.append(f'{lines_copy[0]}{lines_copy[1]}{lines_copy[2]}{lines_copy[3]}{lines_copy[4]}{lines_copy[5]}{lines_copy[6]}{lines_copy[7]}{lines_copy[8]}{lines_copy[9]}{lines_copy[10]}{lines_copy[11]}{lines_copy[12]}')

    return art


def read_from_file(filename: str) -> list:
    words = []
    with open (filename, 'r') as file:
        for line in file:
            line.strip().split('\n')
            words.append(line)
    return words