secret = 23
attempt_lives = 5
playerwins = 23
while attempt_lives > 0:
    playerguess = int(input("Pick a secret number between 1 and 50, you have 5 attempts"))
    attempt_lives = attempt_lives - 1
    if playerguess > 23:
        print("🥶")
    elif playerguess < 23:
        print("🧊")
    elif playerguess <= 22:
        print("🔥")
    elif playerguess == 20:
        print("🌡️")
    elif playerguess == 23:
        print("You got the right answer!")
        break
    else:
        continue
    if attempt_lives == 0:
        print("out of lives, the answer was", secret)
        break
    


