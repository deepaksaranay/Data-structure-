# Task 4: Combined Operations

# Base data from previous tasks
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"]
categories = ["Electronics", "Accessories", "Accessories", "Electronics", "Audio", "Electronics"]

price_dict = {
    "Laptop": 749.99,
    "Mouse": 25.99,
    "Keyboard": 49.99,
    "Monitor": 299.99,
    "Headphones": 89.99,
    "Webcam": 65.00
}

# 1. Create a list of tuples named catalog: (product_name, price, category)
catalog = [
    (products[i], price_dict[products[i]], categories[i])
    for i in range(len(products))
]
print("Catalog:")
for item in catalog:
    print(" ", item)

# 2. From catalog, create category_to_products: {category: [list of product names]}
category_to_products = {}
for product_name, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product_name)

print("\nCategory to Products mapping:")
for cat, prods in category_to_products.items():
    print(f"  {cat}: {prods}")

# 3. Print all products in the category with the maximum number of products
largest_category = max(category_to_products, key=lambda c: len(category_to_products[c]))
print(f"\nCategory with most products: '{largest_category}'")
print("Products in this category:", category_to_products[largest_category])
