# Task 1: Product Collections (Lists & Tuples)

# 1. Create a list named products with at least 6 product names
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"]

# 2. Create a tuple named sample_product that stores (product_name, price, category)
sample_product = ("Laptop", 799.99, "Electronics")

# 3. Print the 2nd and last product from the products list
print("2nd product:", products[1])
print("Last product:", products[-1])

# 4. Append two new product names to products and print the updated list
products.append("USB Hub")
products.append("Desk Lamp")
print("Updated products list:", products)

# Extra (optional): Convert sample_product to a list, change its price, convert back to tuple
sample_list = list(sample_product)
sample_list[1] = 749.99  # Updated price
sample_product = tuple(sample_list)
print("Updated sample_product tuple:", sample_product)
