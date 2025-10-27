file = open("friends.txt", "w+")
file.writelines(["john\n", "john2\n", "not john\n", "maybe john\n"])
file.close()  # close after writing

file = open("friends.txt", "r")
lines = file.readlines()  # returns ['john\n', 'john2\n', 'not john\n', 'maybe john\n']
print(lines)
x=0
for char in lines:
    x+=1
print(x)
file.close()

