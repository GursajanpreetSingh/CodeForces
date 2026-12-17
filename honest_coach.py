t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    arr.sort(reverse=True)
    ans = 1001
    for i in range(n-1):
        ans = min(ans,arr[i]-arr[i+1])
    print(ans)
