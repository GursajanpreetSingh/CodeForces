n, m = map(int, input().split())

for num in range(n + 1, 51):
    for d in range(2, int(num ** 0.5) + 1):
        if num % d == 0:
            break
    else:
        print("YES" if num == m else "NO")
        break
else:
    print("NO")
