
file_in = open('sequences.0.txt', 'r')
lines = file_in.readlines()
file_in.close()

names = []
orgs = []
seqs = []

for line in lines:
    line = line.strip()
    if line != "":
        parts = line.split('\t')
        names.append(parts[0])
        orgs.append(parts[1])
        seqs.append(parts[2])

file_cmd = open('commands.0.txt', 'r')
cmds = file_cmd.readlines()
file_cmd.close()

file_out = open('genedata.txt', 'w')

file_out.write("Анастасия Почебут\n")
file_out.write("Genetic Searching\n")

num = 1

for cmd in cmds:
    cmd = cmd.strip()
    if cmd == "":
        continue

    parts = cmd.split('\t')
    action = parts[0]

    num_str = str(num)
    if num < 10:
        num_str = "00" + num_str
    elif num < 100:
        num_str = "0" + num_str

    file_out.write("------------------------------------------------------\n")

    if action == "search":
        word = parts[1]
        file_out.write(num_str + "   search   " + word + "\n")

        found = False
        for i in range(len(seqs)):
            if word in seqs[i]:
                file_out.write("organism\t\t\t\tprotein\n")
                file_out.write(orgs[i] + "\t" + names[i] + "\n")
                found = True

        if found == False:
            file_out.write("NOT FOUND\n")

    elif action == "diff":
        name1 = parts[1]
        name2 = parts[2]
        file_out.write(num_str + "   diff   " + name1 + "\t" + name2 + "\n")
        file_out.write("amino-acids difference:\n")

        idx1 = -1
        idx2 = -1
        for i in range(len(names)):
            if names[i] == name1:
                idx1 = i
            if names[i] == name2:
                idx2 = i

        if idx1 == -1 or idx2 == -1:
            file_out.write("MISSING: ")
            if idx1 == -1 and idx2 == -1:
                file_out.write(name1 + ", " + name2 + "\n")
            elif idx1 == -1:
                file_out.write(name1 + "\n")
            else:
                file_out.write(name2 + "\n")
        else:
            s1 = seqs[idx1]
            s2 = seqs[idx2]

            min_len = len(s1)
            if len(s2) < len(s1):
                min_len = len(s2)

            diff = 0
            for i in range(min_len):
                if s1[i] != s2[i]:
                    diff = diff + 1

            if len(s1) > len(s2):
                diff = diff + (len(s1) - len(s2))
            if len(s2) > len(s1):
                diff = diff + (len(s2) - len(s1))

            file_out.write(str(diff) + "\n")

    elif action == "mode":
        name = parts[1]
        file_out.write(num_str + "   mode   " + name + "\n")
        file_out.write("amino-acid occurs:\n")

        idx = -1
        for i in range(len(names)):
            if names[i] == name:
                idx = i

        if idx == -1:
            file_out.write("MISSING: " + name + "\n")
        else:
            text = seqs[idx]
            alphabet = "ACDEFGHIKLMNPQRSTVWY"
            best_letter = ""
            max_count = 0

            for letter in alphabet:
                count = 0
                for char in text:
                    if char == letter:
                        count = count + 1

                if count > max_count:
                    max_count = count
                    best_letter = letter

            file_out.write(best_letter + "\t" + str(max_count) + "\n")

    num = num + 1

file_out.close()