rows = [
    int(line.strip()[::-1].replace(".", "0").replace("#", "1"), 2)
    for line in open("3.txt")
    if line.strip()
]
print(rows)

h = len(rows)
w = len(open("3.txt").readline().strip())

n = min(h, w)
part1 = part2 = 0

for s in range(1, n):
    for b in range(s):
        a = s - b

        for y in range(h - s):
            count = (
                (rows[y] << a)
                & rows[y + b]
                & (rows[y + a] << s)
                & (rows[y + s] << b)
            ).bit_count()

            part2 += count

            if b == 0:
                part1 += count

print("Part 1:", part1)
print("Part 2:", part2)