inventory = ['notebook', 'pen', 'eraser', 'ruler']


def view_inventory():
    if not inventory:
        print("Inventory is empty.")
    else:
        print("Current inventory:")
        for item in inventory:
            print(f"- {item}")


def add_item():
    item = input("Enter the item name to add: ").strip()
    if not item:
        print("Item name cannot be empty.")
        return
    if item.lower() in [existing.lower() for existing in inventory]:
        print(f"'{item}' is already in the inventory.")
        return
    inventory.append(item)
    print(f"'{item}' added to the inventory.")


def remove_item():
    item = input("Enter the item name to remove: ").strip()
    if not item:
        print("Item name cannot be empty.")
        return
    for index, existing_item in enumerate(inventory):
        if existing_item.lower() == item.lower():
            del inventory[index]
            print(f"'{existing_item}' removed from the inventory.")
            return
    print(f"'{item}' is not in the inventory.")


while True:
    print("\nInventory Menu")
    print("1. View items")
    print("2. Add item")
    print("3. Remove item")
    print("4. Sort items")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    if choice == '1':
        view_inventory()
    elif choice == '2':
        add_item()
    elif choice == '3':
        remove_item()
    elif choice == '4':
        inventory.sort()
        print("Inventory items sorted.")
    elif choice == '4':
        print("Exiting inventory system.")
        break
    else:
        print("Invalid choice. Please try again.")
