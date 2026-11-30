t = int(input())
for _ in range(t):
    n = int(input())
    ans = []
    if n<=10:
        ans.append(n)
    else:
        str_n = str(n)
        for i in range(len(str_n)):
            if(str_n[i]!='0'):
                ans.append(int(str_n[i])* (10**(len(str_n)-1-i)))
    print(len(ans))
    print(*ans)