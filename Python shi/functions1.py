def fact(n):
    result=1
    for i in range(1,n+1):
        result *=i
    print("the fact is",result)
n=int(input("pick a number"))
fact(n)