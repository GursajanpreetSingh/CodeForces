t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    seen = set()
    balloons = 0
    for el in s:
        if el in seen:
            balloons += 1
        else:
            balloons += 2
            seen.add(el)
    print(balloons)