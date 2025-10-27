table = [1, 2, 3]
lmao=[]

for i in range(1, 4):
    mult = []
    for num in table:
        mult.append(num * i)
    lmao.append(mult)
print(lmao)