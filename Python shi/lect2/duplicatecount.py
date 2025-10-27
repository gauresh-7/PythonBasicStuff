arr=[11,23,4,11,11,4,4]
seen=set()
duplicates=0
for x in arr:
    if x not in seen:
        seen.add(x)
    else:
        duplicates+=1
print(duplicates)