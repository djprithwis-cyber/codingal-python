import random


print("=================\nhomework conter\n===================")
homework = 5
completedh = 0
tasknum = 1
while tasknum <= homework:
    print(random.choice([
        "home now is 2 + 2",
        "homework now is 77 + 20 - 20",
        "homework now is 100 + 100",
        "homework now is 50 + 50 + 500",
    ]))
    ans = (input("ans is"))
    if ans == "4":
        print("correct")
        homework = homework - 1
        completedh = completedh + 1
        print("")
        print("homework left",homework)
        print("completed",completedh) 
    elif ans == "77":
        print("correct")
        homework = homework - 1
        completedh = completedh + 1
        print("")
        print("homework left", homework)
        print("completed", completedh)
    elif ans == "200":
        print("correct")
        homework = homework - 1
        completedh = completedh + 1
        print("")
        print("homework left", homework)
        print("completed", completedh)
    elif ans == "600":
        print("correct")
        homework = homework - 1
        completedh = completedh + 1
        print("")
        print("homework left", homework)
        print("completed", completedh)
    else: 
        print("error2936whorng")
        homework = homework + 1
        print("error111 more homework comming")
        print("homework left. now",homework)
