cart =[]
cart.append("apple")
def addItem(item):
    cart.append(item)
    print("Item added to cart:", item)

def removeItem(item):
    if item in cart:
        cart.remove(item)
        print("Item removed from cart:", item)
    else:
        print("Item not found in cart:", item)
def updateItem(oldItem, newItem):
    if oldItem in cart:
        index = cart.index(oldItem)
        cart[index] = newItem
        print(f"Item updated from {oldItem} to {newItem}.")
    else:
        print("Item not found in cart:", oldItem)
def sortItems():
    cart.sort()
    print("Items sorted in cart.")
print("Welcome to the Shopping Cart Program!")
print("1. Add item to cart")
print("2. Remove item from cart")
print("3. View cart items")
print("4. Exit")
print("5. Update item in cart")
print("6. Sort items in cart")
choice = input("Enter your choice (1-6): ")
if choice == '1':
      value = input("Enter item to add: ")
      addItem(value)
elif choice == '2':
      value = input("Enter item to delete: ")
      removeItem(value)
elif choice == '3':
      print(f"Current list: \n ")
      for item in cart:
          print(f"- {item}")
elif choice == '4':
      print("Exiting program.")
elif choice == '5':
      oldItem = input("Enter item to update: ")
      newItem = input("Enter new item name: ")
      updateItem(oldItem, newItem)
elif choice == '6':
      sortItems()
else:
      print("Invalid choice. Please enter a number from 1 to 6.")
