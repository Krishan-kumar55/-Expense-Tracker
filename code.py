import random

def Guess_Game():
    lucky_num = random.randint(1,50)
    while True:
        user_num = int(input("Guess the lucky num: "))
        if user_num == lucky_num:
            print("You Won!. game is Over Now!!")
            break
        elif user_num < lucky_num:
            print("Too Low! you try again..")
        else:
            print("Too High you try agin..")
    print("Thank you for playing!.")

Guess_Game()
