t = int(input())
for _ in range(t):
    s = input()
    print("YES" if s[:len(s)//2]==s[len(s)//2:] else "NO")
    