chores = 4
print("today",chores)
conter = 0
chores_nums = 1
while chores_nums <= chores:
    print("")
    print("")
    finnsed = (input("is it finished?"))

     
    if finnsed == "y":
        print("")
        chores = chores - 1
        print("chores left",chores)
    else:
        print("more chores are comming")
        print("")
        chores = chores + 1
        print("left now",chores)