# Step 1: Create a list of product dictionaries
products = [
    {'name': 'Laptop', 'price': 1200, 'stock': 15},
    {'name': 'Mouse', 'price': 25, 'stock': 50},
    {'name': 'Keyboard', 'price': 75, 'stock': 0},
    {'name': 'Monitor', 'price': 300, 'stock': 10},
    {'name': 'Webcam', 'price': 50, 'stock': 25}
]

print("Original Products:")
for p in products:
    print(p)

# Step 2: Sort products by price using lambda
sorted_by_price = sorted(products, key=lambda product: product['price'])

print("Products sorted by price:")
for p in sorted_by_price:
    print(p)

# Step 3: Filter products that are in stock using lambda
products_in_stock = list(filter(lambda product: product['stock'] > 0, products))

print("Products currently in stock:")
for p in products_in_stock:
    print(p)

# Step 4: Get names of products in stock using map and lambda
product_names_in_stock = list(map(lambda product: product['name'], products_in_stock))

print("Names of products in stock:")
print(product_names_in_stock)