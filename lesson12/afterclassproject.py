#1.

print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")
print("➡➡➡➡➡➡➡➡ GROCERY BILLING QUEUE ⬅⬅⬅⬅⬅⬅⬅⬅")
print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")
#2.

low_price_items = medium_price_items = high_price_items = 0
customers_served = 0
total_sales = 0
billing = True

#3.

while billing:
    customer_name = input("Enter customer name:: ")
    item_count = int(input("Total items:: "))
    if item_count <= 0:
        print("💀Error💀")
        continue
    customer_total = 0
    item_number = 1
#4.

    while item_number <= item_count:
        item_name = input("Item Name:: ")
        price = int(input("Item Price:: 💲 "))
        quantity = int(input("Item Quantity (units):: "))
        item_total = price * quantity
        customer_total = item_total + customer_total
        item_number = item_number + 1
        customers_served = customers_served + 1
        total_sales = total_sales + 1
        break
#5.

    if price <= 0 or quantity <= 0:
        print("💀Error💀")
        print(f"{item_name}:: {quantity} x {price} = {item_total}")
        if price < 50:
            low_price_items += quantity
        elif price >= 50 and price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity
    
        item_number = (item_number + 1)
        customers_served = (customers_served + 1)
#6.
  
    total_sales + customers_served
    print(f"💲{customer_total} is the customer total...")
    again = input("Next customer? (yes/no): ")
    if again != "yes":
        billing = False
#7.

for band in ("Low Price Items", "Medium Price Items", "High Price Items"):
    if band == "Low Price Items":
        count = low_price_items
    elif band == "Medium Price Items":
        count = medium_price_items
    else:
        count = high_price_items
    print(f"{band}:: {count} units : ", end="")
    print(f"Today {customers_served} customers were served.")
print(f"Customer served::{customers_served} and Total Sales::{total_sales}.")
print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")
print("➡➡➡➡➡➡➡➡ THANKS FOR CHOOSING US!! ⬅⬅⬅⬅⬅⬅⬅⬅")
print("=======😊==========⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇⬇==========😊=======")