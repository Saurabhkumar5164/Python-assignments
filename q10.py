files = ["file1.txt", "file2.txt", "file3.txt"]

unique_lines = set()

for filename in files:

    with open(filename, "r") as file:

        for line in file:
            unique_lines.add(line.strip())

with open("merged.txt", "w") as output:

    for line in sorted(unique_lines):
        output.write(line + "\n")

print("Files merged successfully.")