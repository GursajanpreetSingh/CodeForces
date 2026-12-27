t = int(input())
for _ in range(t):
    n = int(input())
    s = input()
    printed = set()
    memory = []
    for i in range(n):
        if s[i]=='1':
            memory.append(i+1)
        elif s[i]=='2':
            if len(memory)>0:
                printed.add(memory.pop())
            else:
                printed.add(i+1)
        else:
            printed.add(i+1)
    not_printed = []
    for i in range(1,n+1):
        if i not in printed:
            not_printed.append(i)
    print(len(not_printed))
    print(*not_printed)
