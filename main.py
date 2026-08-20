import random
playing = True
number = str(random.randint(99,110))
print("i will generate a number from 99 to 110 and you have to guess it good luck")
while playing:
    guess = input("give your best guess\n")
    if number == guess:
        print("you win")
        print("the number was", number)
        break
    else:
        print("try again")
# activity 2
while True:
    user_action=input("enter your choice(rock, paper, scissors): ")
    posible_actions = ["rock", "paper", "scissors"]
    computer_action=random.choice(posible_actions)
    print(f"you chose {user_action}, computer choice{computer_action}")


    if user_action == computer_action:
        print("its a tie")
    elif user_action == "rock":
        if computer_action == "scissors" :
            print("you win")
        else:
            print("you lose")
    elif user_action == "paper":
            if computer_action == "scissors" :
                print("you lose")
            else:
                print("you win")
    elif user_action == "scissors":
            if computer_action == "paper" :
                print("you win")
            else:
                print("you lose")
    play_again=input("Y/N")
    if play_again!= "Y":
         break
#activity 3
import math
print(math.ceil(898989.1))
print(math.floor(67.9))
print(math.copysign(10,-100))
print(math.fabs(-500))
print(math.gcd(22, 66))