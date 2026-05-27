



import random
import time
#main


#CHARCTER STATS
gojo_hp=300
sukuna_hp=300
gojo_ce=600
sukuna_ce=600
#Moveset
#Charcter=[Ablity, Damage, CE Required]
gojo_moves=[
    ["Barrage Punches" , 30, 30],
    ["Dodging" , -40, 0],
    ["Maximum Output Blue", 80, 80],
    ["Reverasl red", 70, 70],
    ["Healing", 10, -100],
    ["Domain Expanison", 100, 150] ]

Sukuna_moves=[
    ["Cleave", 40, 60],
    ["Dismantle" , 30,  40],
    ["Fire Arrow", 80, 100],
    ["Domain Expanison", 100, 150],
    ["Healing", 20, 100]
]


scenarios = [
"Gojo and Sukuna trade blows!, You both lose 20 HP",
"Gojo throws a building at Sukuna!,  Gojo loses 30 CE",
"Sukuna launches a deadly cleave!, Gojo loses 50 HP ",
"Both fighters move at insane speed!, Both fighters lose 50 CE",
"Gojo uses blue to send sukuna flying, Sukuna loses 40 HP",
"Gojo taunts Sukuna, Gojo gains 10 CE",
"Both fighters go back and forth in the sky, No HP lost",
"Sukuna knocks gojo into a building, Gojo loses 40 HP and Sukuna Loses 30 CE",
"Gojo leg sweeps Sukuna, Gojo Gains 50 CE and Sukuna loses 20 HP"
]

#Functions
def cpu_choose_moves():
    move_Index=random.randint(0, len(Sukuna_moves)-1)
    return move_Index


def show_status():
    print("===================================")
    print(" GOJO VS SUKUNA SIMULATOR")
    print("===================================")
    time.sleep(1)
    player_name = input("Enter your name, sorcerer: ")
    time.sleep(1)
    print("Welcome,", player_name + "!")
    time.sleep(2)
    print(" Your mission is to defeat Sukuna before your HP or CE reaches zero!")
    time.sleep(2)
    print(" A random event will happen after every round so be prepared")
    time.sleep(2)
    print("Ready?....FIGHT")
    print("--------------------")
    time.sleep(2)
    print("Gojo HP:", gojo_hp, "| CE:", gojo_ce)
    print("Sukuna HP:", sukuna_hp, "| CE:", sukuna_ce)
    print("--------------------")
    time.sleep(2)
    print("===== NEW ROUND =====")
    time.sleep(2)
    print("Gojo prepares an attack...")




def battle_round():
    time.sleep(2)
    global gojo_hp, sukuna_hp, gojo_ce, sukuna_ce

    print("Choose Gojo's Move:")
    for i in range(len(gojo_moves)):
        print(i+1, "-", gojo_moves[i][0],
              "| Damage:", gojo_moves[i][1],
              "| CE:", gojo_moves[i][2])

    choice = int(input("Pick a move: ")) - 1
    gojo_move = gojo_moves[choice]

    sukuna_move = Sukuna_moves[cpu_choose_moves()]

    print("Gojo used:", gojo_move[0])
    print("Sukuna used:", sukuna_move[0])


    gojo_ce -= gojo_move[2]
    sukuna_ce -= sukuna_move[2]
    if gojo_move[0] == "Dodging":
        print("Gojo dodged!")

    elif sukuna_move[0] == "Dodging":
        print("Sukuna dodged!")

    else:
        gojo_hp -= sukuna_move[1]
        sukuna_hp -= gojo_move[1]
        print("Both attacks hit!")
    time.sleep(2)
    print("--------------------")
    print("Gojo HP:", gojo_hp, "| CE:", gojo_ce)
    print("Sukuna HP:", sukuna_hp, "| CE:", sukuna_ce)
    print("--------------------")
       # --- DOMAIN CLASH SYSTEM ---
    if gojo_move[0] == "Domain Expanison" and sukuna_move[0] == "Domain Expanison":


        print("DOMAIN CLASH!!!")



def play_scenario():


    scene = random.choice(scenarios)
    time.sleep(2)
    print("--------------------")
    print("SCENARIO EVENT:")
    print(scene)
    print("--------------------")
    if "both lose 20 HP" in scene:
        gojo_hp-20
        sukuna_hp-20
    elif "Gojo loses 30 CE" in scene:
        gojo_ce-30
    elif "Gojo loses 50 HP" in scene:
        gojo_hp-50
    elif "Both fighters lose 50 CE" in scene:
        gojo_ce-50
        sukuna_ce-50
    elif "Sukuna loses 40 HP" in scene:
        sukuna_hp-40
    elif "Gojo gains 10 CE" in scene:
        gojo_ce + 10
    elif "Gojo Gains 50 CE" in scene:
        gojo_ce + 50
        sukuna_hp-20
    print("===== NEW ROUND =====")
#Main
show_status()
for round_number in range(10):

    battle_round()
    play_scenario()
    if gojo_hp <= 0 or gojo_ce <= 0:
        print("Gojo has been defeated! Sukuna wins!")
        break
    if sukuna_hp <= 0 or sukuna_ce <= 0:
        print("Sukuna has been defeated! Gojo wins!")
        break


