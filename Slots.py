import random
import time
credit=0
cashout=0
Slots=[ '♥','7']

print("Welcome to the slot machine,")
print("each spins costs 10 credits")
money=input("how many credits do you want to depoist 20/50/100?")
print(f"you have inserted {money}")
credit=money
print(credit)
time.sleep(0.7)
while True:

    pick=input("Type S to spin,Type Q to quit,Type C to cashout --")
    if pick== "Q":
        break

    if pick== "S":

        if credits <=10:
            print("you dont have any credits left")
            break

        pick1=random.choice(Slots)
        pick2=random.choice(Slots)
        pick3=random.choice(Slots)

        time.sleep(1)
        print(pick1)
        print(pick2)
        print(pick3)
        if pick1==pick2==pick3:

            print("you win")
            cashout=cashout+50
            credit==credit-10

        if pick1== "7" and pick2== "7" and pick3== "7":
                    print("You won the jackpot")
                    cashout=cashout+500
                    credit==credit-10

        else:
            print("you lose")



    if pick=="C":
         print(f"you have stopped playing and collected a total of {cashout} credits")
         break

