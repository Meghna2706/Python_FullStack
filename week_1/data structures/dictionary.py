inventory = {
    "SKU001": {"name": "Wireless Mouse", "quantity": 50, "price": 25.99},
    "SKU002": {"name": "Mechanical Keyboard", "quantity": 25, "price": 75.00},
    "SKU003": {"name": "USB-C Hub", "quantity": 100, "price": 39.95}
}

def get_product_details(sku):
    product = inventory.get(sku)
    if product:
        print(f"Product: {product['name']} (SKU: {sku})")
        print(f"  Quantity in stock: {product['quantity']}")
        print(f"  Price: ${product['price']:.2f}")
    else:
        print(f"Product with SKU '{sku}' not found.")

def update_stock(sku, quantity_change):
    product = inventory.get(sku)
    if product:
        product['quantity'] += quantity_change
        print(f"Updated stock for {sku}. New quantity: {product['quantity']}")
        if product['quantity'] <= 0:
            print(f"  Warning: {sku} is out of stock!")
    else:
        print(f"Product with SKU '{sku}' not found for stock update.")

# --- Using the inventory --- 
get_product_details("SKU001")
get_product_details("SKU003")
get_product_details("SKU999") # Non-existent SKU

update_stock("SKU002", -10) # Sold 10 keyboards
update_stock("SKU001", 20)  # Received 20 mice
update_stock("SKU003", -100) # Sold all USB-C hubs
update_stock("SKU003", 5)   # Attempt to update stock for an out-of-stock item

print("--- Final Inventory State ---")
for sku, details in inventory.items():
    print(f"{sku}: {details}")