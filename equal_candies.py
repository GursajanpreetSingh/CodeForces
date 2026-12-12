t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    mini = min(arr)
    eat = 0
    for el in arr:
        if el > mini:
            eat += el-mini
    print(eat)