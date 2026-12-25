stock = []

def add_product(name ,category ,quantity, price):
    product = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price,
    }
    stock.append(product)
    print(f"Added: {name} - {category} - Qty: {quantity} - ${price}")

add_product("Lays", "Snacks", 60, 2.00)
add_product("Green Bar Soap","Household",1 , 1.50)
add_product("Dishwash", "Household", 20, 2.00)
print(stock)
