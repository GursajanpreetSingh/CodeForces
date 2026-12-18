t = int(input())
for _ in range(t):
    n = int(input())
    s1 = input()
    s2 = input()
    possible = True
    for i in range(n):
        if (s1[i]=='R' and s2[i]!='R') or (s2[i]=='R' and s1[i]!='R'):
            possible=False
            break

    print("YES" if possible else "NO")