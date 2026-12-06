print("ATM CASH DISPENSER")
total_100 = total_50 = total_20 = total_10 = total_5 =total_1 = 0
customersServed = 0
total_cash_dispensed = 0
serving = True

while serving:
    name = input("Enter customer name:")
    ammount = int(input(f"Hello!!{name} Enter withdrawl ammount: "))
    if ammount <= 0:
        print("INVALID AMMOUNT!! ENTER POSITIVE AMMOUNT...")
        continue
    print(f"Dispensing {ammount} units for {name}.")
    remaining = ammount
    idx = 1
    while idx <= 6:
        if idx == 1: Value = 100
        elif idx == 2: Value = 50
        elif idx == 3: Value = 20
        elif idx == 4: Value = 10
        elif idx == 5: Value = 5
        else: Value = 1
        count = remaining // Value
        if count >= 0:
            print(f"{count} X {Value} - unit notes = {count * Value}")
            remaining -= count * Value
            if Value == 100:    total_100 += count
            elif Value == 50:    total_50 += count
            elif Value == 20:    total_20 += count
            elif Value == 10:    total_10 += count
            elif Value == 5:    total_5 += count
            else: total_1 += count
        idx += 1
    customersServed += 1
    total_cash_dispensed += ammount
    print(f"TRANSACTION COMPLETE {name}!!")
    again = input("Next customer(yes|no): ")
    if again != "yes":
        serving = False

print("DAILY DEMONSTRATE REPORT")
for slot in range(1,7):
    if slot == 1: Value , total = 100 , total_100
    elif slot == 2: Value , total = 50, total_50
    elif slot == 3: Value , total = 20 , total_20
    elif slot == 4: Value , total = 10 , total_10
    elif slot == 5: Value , total = 5 , total_5
    else:Value , total = 1 , total_1
    if total > 0:
        print(f"{Value} -- Unit Notes dispensed:{total}",end = "")
        for note in range(total):
            print("=",end = "")

print(f"Customers served:{customersServed}")
print(f"Total Dispensed:{total_cash_dispensed} units")
