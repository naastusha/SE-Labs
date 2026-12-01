def read_sequences(filename):
    file_in = open(filename, 'r')
    lines = file_in.readlines()
    file_in.close()
    names, orgs, seqs = [], [], []
    for line in lines:
        line = line.strip()
        if line:
            parts = line.split('\t')
            names.append(parts[0])
            orgs.append(parts[1])
            seqs.append(parts[2])
    return names, orgs, seqs


def read_commands(filename):
    file_cmd = open(filename, 'r')
    cmds = file_cmd.readlines()
    file_cmd.close()
    return [cmd.strip() for cmd in cmds if cmd.strip()]


def op_search(word, names, orgs, seqs):
    res = ""
    found = False
    for i in range(len(seqs)):
        if word in seqs[i]:
            res += "organism\t\t\t\tprotein\n" + orgs[i] + "\t" + names[i] + "\n"
            found = True
    return res if found else "NOT FOUND\n"


def op_diff(name1, name2, names, seqs):
    idx1 = names.index(name1) if name1 in names else -1
    idx2 = names.index(name2) if name2 in names else -1

    if idx1 == -1 or idx2 == -1:
        missing = []
        if idx1 == -1: missing.append(name1)
        if idx2 == -1: missing.append(name2)
        return "MISSING: " + ", ".join(missing) + "\n"

    s1, s2 = seqs[idx1], seqs[idx2]
    diff = sum(1 for i in range(min(len(s1), len(s2))) if s1[i] != s2[i])
    diff += abs(len(s1) - len(s2))
    return str(diff) + "\n"


def op_mode(name, names, seqs):
    if name not in names:
        return "MISSING: " + name + "\n"
    text = seqs[names.index(name)]
    alphabet = "ACDEFGHIKLMNPQRSTVWY"
    best_letter, max_count = "", 0
    for letter in alphabet:
        count = text.count(letter)
        if count > max_count:
            max_count, best_letter = count, letter
    return best_letter + "\t" + str(max_count) + "\n"


def main():
    names, orgs, seqs = read_sequences('sequences.0.txt')
    cmds = read_commands('commands.0.txt')

    with open('genedata.txt', 'w') as f:
        f.write("Почебут Анастасия\nGenetic Searching\n")
        for num, cmd in enumerate(cmds, 1):
            parts = cmd.split('\t')
            action = parts[0]
            f.write("-" * 54 + "\n")
            f.write(f"{num:03d}   {action}   " + "\t".join(parts[1:]) + "\n")

            if action == "search":
                f.write(op_search(parts[1], names, orgs, seqs))
            elif action == "diff":
                f.write("amino-acids difference:\n" + op_diff(parts[1], parts[2], names, seqs))
            elif action == "mode":
                f.write("amino-acid occurs:\n" + op_mode(parts[1], names, seqs))

    with open('genedata.txt', 'r') as f:
        print(f.read())


if __name__ == "__main__":
    main()