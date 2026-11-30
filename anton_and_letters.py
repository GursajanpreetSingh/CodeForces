s = input()
seen = set()
for el in s:
    if el>='a' and el<='z':
        seen.add(el)
print(len(seen))
