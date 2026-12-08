secret = 27
attempt_lives = 5

while attempt_lives > 0:
    playerguess = int(input("Pick a secret number between 1 and 50: "))
    attempt_lives = attempt_lives - 1

    if playerguess == secret:
        print("You got the right answer!")
        break
    else:
        if playerguess > secret:
            diff = playerguess - secret
        else:
            diff = secret - playerguess

        if diff >= 20:
            print("🧊 Ice cold!")
        elif diff >= 10:
            print("🥶 Cold.")
        elif diff >= 5:
            print("🌡️ Warm!")
        else:
            print("🔥 Hot!")
        if attempt_lives > 0:
            print("Lives left: ", end="")
            for i in range(attempt_lives):
                print("❤️ ", end="")
            print()

if playerguess != secret:
    print("Out of lives, the answer was", secret)

