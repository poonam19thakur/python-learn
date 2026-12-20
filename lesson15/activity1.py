def greet_customer():
    print("WELCOME TO THE LEMONADE STAND!!")
    print("FRESH LEMONADE MADE JUST FOR YOU!!")

greet_customer()

price_per_cup = float(input("PRICE PER CUP (INR): "))
cups_sold = int(input("CUPS SOLD: "))

def calculateTotal(price,cups):
    return price * cups

total_cost = calculateTotal(price_per_cup , cups_sold)

rounded_total = round(total_cost,2)

print(f"TOTAL COST IS {rounded_total}")

ammount_paid = float(input("AMMOUNT PAID BY CUSTOMER: "))

def calculate_change(ammount_paid , totalCost):
    return round(ammount_paid - totalCost,2)

change_due = calculate_change(ammount_paid , rounded_total)
def thank_you_message():
    if cups_sold >= 5:
        print("BIG HONOUR!!\n","THANK YOU SIR!!")
    else:
        print('THANK YOU FOR SHOPPING!!')
print("=====BILL=====")
print(f"Price per cup {price_per_cup}")
print(f"CUPS SOLD {cups_sold}")
print(f"TOTAL COST {total_cost}")
print(f"ROUNDED TOTAL {rounded_total}")
thank_you_message()

