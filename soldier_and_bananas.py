k,n,w = map(int,input().split())

total_money = int((w*(1+w)/2)*k)

print(max(0,total_money-n))