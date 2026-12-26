t = int(input())
for _ in range(t):
    n = int(input())
    s = input()

    solved = 0
    for i in range(26):
        letter = chr(ord('A')+i)
        if s.count(letter)>= i+1:
            solved +=1

    print(solved)