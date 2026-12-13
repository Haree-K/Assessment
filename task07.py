total_purchase = 0
total_sales = 0

for day in range(1, 3):
    print("Day", day)

    buy_qty = int(input("Enter purchase quantity: "))
    buy_price = float(input("Enter purchase price per unit: "))

    sell_qty = int(input("Enter selling quantity: "))
    sell_price = float(input("Enter selling price per unit: "))

    total_purchase += buy_qty * buy_price
    total_sales += sell_qty * sell_price

print("\nTotal Purchase Amount:", total_purchase)
print("Total Sales Amount:", total_sales)

if total_sales > total_purchase:
    profit = total_sales - total_purchase
    percentage = (profit / total_purchase) * 100

    print("Profit Amount:", profit)
    print("Profit Percentage:", percentage, "%")

elif total_purchase > total_sales:
    loss = total_purchase - total_sales
    percentage = (loss / total_purchase) * 100

    print("Loss Amount:", loss)
    print("Loss Percentage:", percentage, "%")

else:
    print("No Profit No Loss")
