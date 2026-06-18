import random
print("Welcome to the Number Guessing Game")
print("Choose difficulty level")
print("Easy(guess a number between 1 and 10)")
print("Medium(guess a number between 1 and 50)")
print("Hard(guess a number between 1 and 100)")
while True:
    difficulty = input("difficulty:")
    if difficulty.lower() == "easy":
        secret_number = random.randint(1, 10)

    elif difficulty.lower() == "medium":
        secret_number = random.randint(1,50)

    elif difficulty.lower() == "hard":
        secret_number = random.randint(1,100)

    else:
        print("Invalid Attempts")

    max_attempts = 5
    attempts = 0

    while attempts < max_attempts:

        guess = int(input("Guess the number: "))

        attempts += 1
        attempts_left = max_attempts-attempts

        if guess == secret_number:
            print("You guessed the number")
            break

        elif guess > secret_number:
            print("Too high")

        else:
            print("Too low")

        print("You have {} attempts left".format(attempts_left))

    if attempts == max_attempts:
        print("you lose, the number was {}".format(secret_number))

    restart = input("Do you want to play again? (y/n): ")
    if restart == "y":
        continue
    else:
        print("GAME OVER")
        break