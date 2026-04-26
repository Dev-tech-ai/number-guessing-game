import random

def play_game():
    number = random.randint(1, 100)
    attempts = 0
    guessed = False

    print("Guess the number between 1 and 100")

    while not guessed:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess == number:
                guessed = True
                print("Correct! You guessed it.")
            elif guess > number:
                print("Too high")
            else:
                print("Too low")

        except:
            print("Please enter a valid number")

    print("Attempts:", attempts)

    # basic scoring logic
    if attempts <= 5:
        print("Score: Great")
    elif attempts <= 10:
        print("Score: Good")
    else:
        print("Score: Bad")

play_game()