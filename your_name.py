t = int(input())
for _ in range(t):
    n = int(input())
    s1,s2 = input().split()
    arr1 = list(s1)
    arr1.sort()
    arr2 = list(s2)
    arr2.sort()
    if arr1==arr2:
        print("YES")
    else:
        print("NO")