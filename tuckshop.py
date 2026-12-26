from multiprocessing import Value


stock = [
    {"name": "Green Bar Soap - Sunlight", "category": "Household", "quantity": 30, "price": 1.20},
    {"name": "Popticorns", "category": "Snacks", "quantity": 30, "price": 0.50},
    {"name": "Spuds - Tomato", "category": "Snacks", "quantity": 30, "price": 0.50},
    {"name": "Spuds - Chutney", "category": "Snacks", "quantity": 25, "price": 0.50},
    {"name": "Cooking Oil 2L", "category": "Cooking", "quantity": 18, "price": 3.50},
]

def add_product(name, category, quantity, price):
    product = {"name" : name, "category" : category, "quantity" : quantity, "price" : price}
    stock.append(product)
    print(f"Added: {name}")
 
def sell_product(name, amount):
    for product in stock:
        if product["name"].lower() == name.lower():
            product["quantity"] = product["quantity"] - amount
            print(f"Sold {amount} x {product['name']}. Left: {product['quantity']}")
            return
    print(f"Product {name} not found")

def total_stock_value():
    total = 0
    for product in stock:
        total = total + (product["quantity"] * product["price"])
    return total

def show_stock():
    print("\n--- Current Stock ---")
    for product in stock:
        print(f"{product['name']} | {product['category']} | Qty: {product['quantity']} | ${product['price']}")
print(f"Total Value: ${total_stock_value()}")
print("---------------------\n")

# THE MENU
while True:
    print("1. Show Stock")
    print("2. Add Product")
    print("3. Sell product")
    print("4. Show stock Value")
    print("5. Exit")

    choice_input = input("Choose an option (1-5): ")

    try:
        choice = int(choice_input)
    except ValueError:
      print("Please enter a number 1-5, not letters")
      continue

    if choice == 1:
        show_stock()
    elif choice == 2:
        name = input("Product name: ").strip()
        category = input("Category: ").strip()
        if name == "" or category == "":
            print("Name and category cannot be empty.")
            continue
        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Quantity must be a number.")
            continue
        try:
            price = float(input("Price: "))
        except ValueError:
            print("Price must be a number")
            continue
        if quantity < 0 or price < 0:
            print("quantity and price cant be negative ")
            continue

        add_product(name, category, quantity, price)
    elif choice == 3:
        name = input("Product to sell: ").strip()
        if name == "":
            print("Product name cannot be empty.")
            continue
        try:
            amount = int(input("How many? "))
        except ValueError:
            print("Quantity must be a whole number.")
            continue
        if amount <= 0:
            print("Quantity must be more than 0")
        sell_product(name, amount)
    elif choice == 4:
        print(f"Total Value: ${total_stock_value()}")
    elif choice == 5:
        print("Goodbye! System Closed.")
        break
    else:
        print("invalid choice, try 1-5") 
     
