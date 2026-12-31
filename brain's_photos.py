x, y = map(int, input().split())
coloured = False

for _ in range(x):
    row = input().split()
    for el in row:
        if el in ('C', 'M', 'Y'):
            coloured = True

print("#Color" if coloured else "#Black&White")
