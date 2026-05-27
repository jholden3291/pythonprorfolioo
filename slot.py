import random

slot= ['♠', '♣', '☆', '7']
credit= 0
def spin():
    global credit
    for i in range(1000):

        pick1= random.choice(slot)

        pick2= random.choice(slot)

        pick3= random.choice(slot)


        if pick1 == pick2 and pick1 == pick3 and pick2 == pick3:

         credit = credit - 10
         credit = credit + 100

        if pick1 == "7"  and pick2 == "7" and pick3 == "7":

                credit = credit - 10
                credit = credit + 500

        else:

                    credit = credit - 10

    if credit < 0:
         print(credit)
         print(f" got money from this person ")
    elif credit > 0:
         print(credit)
         print(f" lost money from this person")



def slots():
    global credit
    add= int(input("Would you like to add 50, 100, 500? "))
    if add == 50:
        credit = credit + 50

    elif add == 100:
        credit = credit + 100

    elif add == 500:
        credit = credit + 500


    if credit >= 10:
        while True:
            ask = input("Press 'C' to Continue or 'Q' to quit ")
            if ask == "C":


                pick1= random.choice(slot)
                print(pick1)
                pick2= random.choice(slot)
                print(pick2)
                pick3= random.choice(slot)
                print(pick3)
                if pick1== '♥' and pick2 == pick3:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")

                elif pick2 == '♥' and pick1 == pick3:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")

                elif pick3 == '♥' and pick2 == pick1:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")



                if pick1 == pick2 and pick1 == pick3 and pick2 == pick3:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")
                    if pick1== '♥' and pick2 == pick3:
                     print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")

                elif pick2 == '♥' and pick1 == pick3:
                     print("you won")
                     credit = credit - 10
                     credit = credit + 20
                     print(f"You have {credit} credits left")

                elif pick3 == '♥' and pick2 == pick1:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")
                if pick1 == "7"  and pick2 == "7" and pick3 == "7":
                    print("Jackpot")
                    credit = credit - 10
                    credit = credit + 200
                    print(f"You have {credit} credits left")
                    if pick1== '♥' and pick2 == pick3:
                     print("you won")
                     credit = credit - 10
                     credit = credit + 20
                     print(f"You have {credit} credits left")

                elif pick2 == '♥' and pick1 == pick3:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")

                elif pick3 == '♥' and pick2 == pick1:
                    print("you won")
                    credit = credit - 10
                    credit = credit + 20
                    print(f"You have {credit} credits left")
                else:
                    print("you lost")
                    credit = credit - 10
                    print(f"You have {credit} credits left")
                    if pick1== '♥' and pick2 == pick3:
                     print("you won")
                     credit = credit - 10
                     credit = credit + 20
                     print(f"You have {credit} credits left")

                    elif pick2 == '♥' and pick1 == pick3:
                      print("you won")
                      credit = credit - 10
                      credit = credit + 20
                      print(f"You have {credit} credits left")

                    elif pick3 == '♥' and pick2 == pick1:
                     print("you won")
                     credit = credit - 10
                     credit = credit + 20
                     print(f"You have {credit} credits left")
            elif ask == "Q":
                print(f"You have {credit} ready for payout")
    else:
        print("INSUFFICIENT FUNDS. PLEASE INSERT CREDITS.")

#Main
slots()



