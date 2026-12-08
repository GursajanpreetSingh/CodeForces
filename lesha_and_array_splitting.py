n = int(input())
arr = list(map(int,input().split()))

if sum(arr)!=0:
    print("YES")
    print(1)
    print(1,n)
else:
    for i in range(n):
        if arr[i]!=0:
            print("YES")
            print(2)
            print(1,i+1)
            print(i+2,n)
            break
    else:
        print("NO")



    