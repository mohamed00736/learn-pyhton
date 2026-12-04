total = 0
with open("data/numbers.txt", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line:
            total += int(line)
print(total)
