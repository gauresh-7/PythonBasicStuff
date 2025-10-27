try:
    a=int(input("gimme a number"))
    b=int(input("gimme another"))
    print(a/b)
    print(lmao)
except ArithmeticError:
    print("do you not know basic math?")

except ValueError:
    print("it has to be a number")
except Exception as e:
    print("theres an exception!",e)
finally:
    print("program successful")