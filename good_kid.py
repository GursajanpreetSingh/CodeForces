t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    arr.sort()
    arr[0] = arr[0]+1
    prod = 1
    for el in arr:
        prod *= el
    print(prod)