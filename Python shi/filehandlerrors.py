file = input("Gimme a file name lol")

try:
    file1 = open(file, "r")
    content = file1.read()
    print(content)
    file1.close()
except FileNotFoundError:
    print("That file doesn't exist.")
except PermissionError:
    print("You ain't allowed in.")
except Exception as e:
    print("Exception detected:", e)