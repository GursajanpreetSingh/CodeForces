t = int(input())
for _ in range(t):
    n,x = map(int,input().split())
    arr = list(map(int,input().split()))
    mini = -(-sum(arr)//x)
    maxi = 0
    for num in arr:
        maxi += -(-num//x)
    print(mini,maxi)

    