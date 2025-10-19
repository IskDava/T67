n = int(input("How many files? "))
files = []
for i in range(n):
    files.append(input(f"File {i+1}'s name: "))

with open("train/output_merge.txt", 'w') as out:
    for filename in files:
        with open(filename) as part:
            out.write(part.read())