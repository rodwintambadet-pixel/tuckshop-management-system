#Lesson 1.4 - add products anytime

stock = []

def add_product(name, category, quantity, price):
    product = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price
    }
    stock.append(product)
    print(f"Added: {name} - {category} - Qty: {quantity} - ${price}")

# These are products we already have
add_product("Green Bar Soap - Sunlight", "Household", 30, 1.20)
add_product("Popticorn", "Snack" , 30,0.50)
add_product("Spuds - Tomato", "Snack", 30, 0.50)

# This is the NEW product added after the system was created 
# I just told Meta this about 1 minute ago from last edited, and nothing required rebuilding 
add_product("Spuds - Chutney", "Snack", 25,0.50)
add_product("Cooking Oil", "Cooking", 18, 3.50  )

print("---")
print("Total products in system:", len(stock))
print(stock)

#Lesson1.5
def total_stock_value():
    total = 0
    for product in stock:
        total = total + (product["quantity"] * product["price"])
    return total

print("---")
print("Total money on shelf: $", total_stock_value() )

#Lesson1.6 - Sell Poduct
def sell_product(name, amount):
    for product in stock:
        if product["name"]:
            product["quantity"] = product["quantity"] - amount
            print(f"Sold {amount} x {name}. Left: {product['quantity']}")
            return
    print(f"Product {name} not found")

# A customer buys 5 Popticorns
sell_product("Popticorn", 5)

# A customer buys 2 Cooking oil
sell_product("Cooking oil", 2)

print("---")
print("New total money on shelf: $", total_stock_value())