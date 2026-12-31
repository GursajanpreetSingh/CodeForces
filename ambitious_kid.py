n = int(input())
arr = map(int,input().split())
arr = [abs(el) for el in arr]
print(min(arr))