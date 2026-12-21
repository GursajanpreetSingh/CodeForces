n,k = map(int,input().split())
remainingTime = 4*60 -k
solved = 0
for i in range(1,n+1):
    if remainingTime >= 5*i:
        solved += 1
        remainingTime -= 5*i
    else:
        break
print(min(solved,n))
