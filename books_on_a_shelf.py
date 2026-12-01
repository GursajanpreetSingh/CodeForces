t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    arr.sort()
    count = 1
    el_count = 1
    result = sorted(list(set(arr)))
    for i in range(n-2,-1,-1):
        if arr[i]!=arr[i+1]:
            count += 1
            el_count = 1
        else:
            result.append(arr[i])
            el_count += 1
            if el_count <3:
                count += 1

    print(count)
    print(*result)

