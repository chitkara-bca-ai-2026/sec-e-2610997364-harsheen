#taking user input
item_name = input("Enter the item name: ")
item_price = float(input("Enter the item price per unit: "))
item_quantity = int(input("Enter the item quantity: "))

#calculating the subtotal
subtotal = item_price * item_quantity

#apply discount on subtotal
if subtotal > 5000:
    discount = subtotal * 0.2 # Apply 20% discount
elif subtotal > 2000:
    discount = subtotal * 0.1 # Apply 10% discount
elif subtotal > 1000:
    discount = subtotal * 0.05 # Apply 5% discount
elif subtotal < 1000:
    discount = 0 # No discount

#printing the bill
print("\n----- Bill Details -----")
print("\nItem Name:", item_name)
print("Item Price per Unit: ", item_price)
print("Item Quantity:", item_quantity)
print("Subtotal: ", subtotal)
print("Discount: ", discount)
print("Total Amount: ", subtotal - discount)
   