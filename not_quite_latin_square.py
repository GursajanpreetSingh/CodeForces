t = int(input())
for _ in range(t):
    l1 = input()
    l2 = input()
    l3 = input()
    ls = [l1,l2,l3]
    for l in ls:
        if '?' in l:
            if 'A' not in l:
                print('A')
            elif 'B' not in l:
                print('B')
            elif 'C' not in l:
                print('C')
            break
