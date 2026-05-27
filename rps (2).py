#int
import random
import time
player_score=0
computer_score=0
choices=["rock", "paper", "scissors"]
#funtions




def rps():
    print("Welcome to the rps game")
    time.sleep(2)
    print("------------------------------------------------------")
    while True:
        player = input("play a move(rock, paper, scissors) or 'quit'  ")
        if player=="quit":
            print("thank you for playing")
            break
        if player not in choices:
            print("Wrong Choice dumby, Try again.")
        computer=random.choices(choices)
        print(f"computer chose:{computer}")
        if (player=="rock" and computer=="rock") or (player=="paper" and computer=="paper") or (player=="scissors" and computer=="scissors"):

            print("it's a tie")
        elif(player=="rock" and computer=="scissors") or  (player=="scissors" and computer == "paper") or  (player=="paper" and computer=="rock"):
            print("you win")
            player_score=player_score + 1
            print(f"the score is {player_score} to {computer_score}")
        else:
            print("you lose")
            computer_score=computer_score + 1
            print(f"the score is {player_score} to {computer_score}")











#main
rps()

