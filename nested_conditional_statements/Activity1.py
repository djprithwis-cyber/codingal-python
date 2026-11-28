print("=========\nwelcome to ride builder\n=========")
option = int(input("1 for bike 2 car"))
if option == 1:
    import time
    time.sleep(2)
    print("loding")
    print("")
    print("bike good one")
    model = int(input("wich moddel 1tesla 2mouaintainer 3zipzap"))
    if model == 1:
        print("good one!tesla")
        print("loding")
        time.sleep(1)
    elif model == 2:
        print("loding")
        time.sleep(2)
        print("good one moddel mouantainer for mountain")
    elif model == 3:
        print("good one zipzap for stunts, manoeuvre")
        print("loding")
        time.sleep(1)
        print("checking")
        time.sleep(1)
        print("scaning")
        time.sleep(1)
        print("complete")
