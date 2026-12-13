t = int(input())
for _ in range(t):
    abc = list(map(int,input().split()))
    abc.sort()
    print(abc[1])