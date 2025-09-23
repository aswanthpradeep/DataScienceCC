cart = ["apple", "banana", "orange"]
print(cart)
print(cart[0])
cart.append("Rambuttan")
print(cart)
def main():
  print("Welcome to cart")
  print("Enter 3 for search ")
  choice = input("Enter A choice")
  if choice == "3":
    searchAnItem()
def searchAnItem():
  searchItem = input("Enter an Item to search ")

  if searchItem in cart:
    print(f" {searchItem} is in the list")
  else:
    print("Not in the List ")
def addItem():
  itemToAdd = input("Enter An tem to Add")
  if itemToAdd in cart:
    print("Item already in exist in The list")
  else:
    cart.append(itemToAdd)
def displayAll():
  print("Your Cart")

  




