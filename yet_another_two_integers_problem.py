t = int(input())
for _ in range(t):
    a,b = map(int,input().split())
    diff = abs(b-a)
    ans = -(-diff//10)
    print(ans)