import time
List=["Wash the dishes   ", "Take out the trash   ", "Clean the shed   ", "fix the bathroom lights   "]
done=[]
print("Here your ToDo list")
print(List)
print("------------------------------------------------------")
time.sleep(2)
while True:
    action = input("Pick a number you would like to do:" \
"1.Add a chore to the list " \
"2.mark an chore done " \
"3.Remove a chore or clear the list " \
"4.leave the list ")
    if action=="4":
        break
    if action=="3":
        pick = input("do you want to remove a chore or clear it?:")
        if pick=="clear" or "Clear" or "Clear it" or "clear it":

            List.clear()
        if pick=="remove" or "Remove" or " remove a chore" or "Remove a chore":
            remove = input(" want do you want to remove:")
            List.remove(remove)
            print("this is now the new list")
            print(List)


    if action=="2":
        mark=input("Nice, what chore did you complete?:")
        if mark in List:
            List.remove(mark)
            done.append(mark)
            print("Marked as done")
            print(done)


    if action=="1":
        add=input("what do you want to add:")
        List.append(add)
        print("this is now the new list")
        print(List)
