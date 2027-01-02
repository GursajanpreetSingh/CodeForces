t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    total = 0
    ones = 0
    for el in arr:
        total += el
        if el==1:
            ones += 1
    if total%2!=0:
        print("NO")
    else:
        if (total//2)%2!=0:
            if ones%2==0 and ones>=2:
                print("YES")
            else:
                print("NO")
        else:
            print("YES")
