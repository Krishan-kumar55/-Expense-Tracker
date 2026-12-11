import random

def Play_Game():
    computer = random.randint(1, 50)

    print("Welcome to the Number Guessing Game!")

    while True:
        try:
            user_num = int(input("Enter your lucky number (1-50): "))

            if user_num < 1 or user_num > 50:
                print("Please enter a number between 1 and 50.")
                continue

            if user_num == computer:
                print("You won the game! Congratulations!")
                break
            elif user_num < computer:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    return "Thank you for playing this game!"

print(Play_Game())


