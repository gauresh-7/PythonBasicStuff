c=int(input("no of units?"))
if c<=100:
    print(c*5)
elif c<100:
        print((c-100)*7+c*5-(c-100)*5)
elif c<200:
    print(10*c-200)