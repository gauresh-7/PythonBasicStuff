t=(1,2,3,7,8,9,5,5)

for x in t:
    y=10-x 
    if y in t:
        if x<y:
            print(x,y)
        elif t.count(x)>1:
            print(x,x)