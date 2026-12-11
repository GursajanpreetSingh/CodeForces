t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    total = sum(arr)
    if total ==n:
        print(0)
    elif total<n:
        print(1)
    else:
        print(total-n)