t = int(input())
for _ in range(t):
    s = input()
    s2 = "codeforces"
    score = 0
    for i in range(len(s)):
        if s[i]!=s2[i]:
            score += 1
    print(score)