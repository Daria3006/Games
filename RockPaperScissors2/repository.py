def read_from_file(filename) -> list[str]:
    with open (filename, 'r') as file:
        art = []
        lines = []
        for line in file:
            if line != '\n':
                lines.append(''.join(line))

        for i in range(6):
            lines_copy = lines[i*6:(i+1)*6]
            art.append(f'{lines_copy[0]}{lines_copy[1]}{lines_copy[2]}{lines_copy[3]}{lines_copy[4]}{lines_copy[5]}')

    return art

def save_to_file(filename, entry_list):
    with open(filename, 'w') as file:
        for entry in entry_list.data:
            file.write(f'{entry.name}: {entry.score}\n')