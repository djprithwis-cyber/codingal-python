Chicken = 9
rice = 3 
cooked_chicken = 12
import time
precookedpizza = 20
pizza_normal = 18
name = (input("put your name to rester or log in"))
print("")
print("hello welcome")
newpople = (input("conformation acount(type it agin(the same acount))"))
if newpople == name:
    print("hello welcome")
else:
    print("rescaning mistakes")
    time.sleep(1)
    print("error1030\ntry checking the error list")
    print("")
print("hello",newpople)
print("=============\ngrosareya\n=========")
print("pricelist\nchicken9\nRice3\ncookedchicken12\npizza18\ncookedpizza20")
print("")
print("hello",newpople)
print("start shopping")

chicken_quantity = int(input("How many chicken? "))
rice_quantity = int(input("How many rice? "))
cooked_chicken_quantity = int(input("How many cooked chicken? "))
precookedpizza_quantity = int(input("How many pre-cooked pizzas? "))
pizza_normal_quantity = int(input("How many normal pizzas? "))

total =(
    Chicken * chicken_quantity
    + rice * rice_quantity
    + cooked_chicken * cooked_chicken_quantity
    + precookedpizza * precookedpizza_quantity
    + pizza_normal * pizza_normal_quantity)

print("colleting data")
time.sleep(1)
print("saving then scaning")
time.sleep(1)
print('scaning')
time.sleep(1)
print("checking")
time.sleep(1)
print("printine")
time.sleep(1)
print("")
print("total $",total)
print("")
print("receipt\n========\n chicken",chicken_quantity)
print("rice",rice_quantity)
print("cooked chicken", cooked_chicken_quantity)
print("pizza", pizza_normal_quantity)
print("cookedpizza", precookedpizza_quantity)
print("total:", total)
print("")
print("thanks for playing this")
