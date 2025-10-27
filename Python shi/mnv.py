import random
h = ["r", "p", "s"]

while True:
    secret = random.choice(h)
    guess = input("Pick a hand (r, p, s, quit): ")

    if guess == "quit":
        print("You have quit.")
        break
    elif guess not in "rps":
        print("Invalid input. Try again!")
    elif guess == secret:
        print("It's a tie!")
    elif guess == "r" and secret == "p" or guess == "p" and secret == "r":
        print("p wins!")
    elif guess == "p" and secret == "s" or guess == "s" and secret == "p":
        print("s wins!!")
    elif guess == "s" and secret == "r" or guess == "r" and secret == "s":
        print("r wins!!")

    print("The computer picked", secret)  # ← Moved inside the loop