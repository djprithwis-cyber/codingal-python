print("========\n grocery billing counter\n=========")
print("net?atbrith")
import time
time.sleep(0.5)
conter = ""
conter2 = ""
conter3= ""
print("python3contorsave")
time.sleep(0.5)
costermer_served = 0
total_pay = 0
print('shop is open(you can close them any time you want!)')
shop = 5
while shop <= 5:
    costermer_served = costermer_served + 1
    name = (input("what is your name? For registration?"))
    items = int(input("how many items?(Number only.)"))
    items_cost = 2
    if items < 3:
        print("small items counter")
        total_pay = items * items_cost
        print("total bill:", total_pay)
        print("customer served:",costermer_served)
    elif items < 6:
        print("big item counter")
        total_pay = items * items_cost
        print("total bill:", total_pay)
        print("customer served:", costermer_served)

    else:
        print("large item counter")
        total_pay = items * items_cost
        print("total bill:", total_pay)
        print("customer served:", costermer_served)