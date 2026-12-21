def greet_customer():
    print("🎨🎨 WELCOME TO OUR SHOP OF ART SUPPLIES 🎨🎨")
    print("YOU WILL GET EVERYTHING BRUSH , PAINT AND PALLETE  ")

greet_customer()

price_per_art_item = float(input("PRICE PER ART ITEM (INR): "))
number_of_items = int(input("ITEMS SOLD: "))

def calculateTotal(price,items):
    return price * items

total_cost = calculateTotal(price_per_art_item , number_of_items)

rounded_total = round(total_cost,2)

print(f"TOTAL COST IS {rounded_total}")

ammount_paid = float(input("AMMOUNT PAID BY CUSTOMER: "))

def calculate_change(ammount_paid , totalCost):
    return round(ammount_paid - totalCost,2)

change_due = calculate_change(ammount_paid , rounded_total)
print(f"CHANGE DUE: {change_due} ")
def thank_you_message():
    if number_of_items >= 5:
        print("BIG HONOUR!!\n","THANK YOU SIR!!")
    else:
        print('THANK YOU FOR SHOPPING!!')
print("==================== BILL ====================")
print(f"PRICE PER ITEM {price_per_art_item}") 
print(f"ITEMS SOLD {number_of_items}") 
print(f"TOTAL COST {total_cost}")
print(f"ROUNDED TOTAL {rounded_total}")
thank_you_message()
print("=============== HAVE A NICE DAY ==============")