def file_reader(filename):

    with open(filename, "r") as file:

        for line in file:

            line = line.strip()

            if line == "":
                continue

            if line.startswith("#"):
                continue

            yield line


for line in file_reader("sample.txt"):
    print(line)