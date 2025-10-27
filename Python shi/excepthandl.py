try:
    a=int(input("gimme a number"))
    b=int(input("another one"))
    print(a/b)
    print(c*b)
except ZeroDivisionError:
    print("you cant divide by 0")
except NameError:
    print("sorry that value doesnt exist")
except ValueError:
    print("you need a number")
else:
    print("you can divide these")
finally:
    print("program executed successfully")