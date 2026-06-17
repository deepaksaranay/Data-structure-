# Task 3: Product Pricing (Dictionaries)

# 1. Create a dictionary price_dict with at least 6 entries (product: price)
price_dict = {
    "Laptop": 799.99,
    "Mouse": 25.99,
    "Keyboard": 49.99,
    "Monitor": 299.99,
    "Headphones": 89.99,
    "Webcam": 65.00
}

# 2. Write small code blocks to:

# Add a new product with price
price_dict["USB Hub"] = 19.99
print("After adding USB Hub:", price_dict)

# Update the price of an existing product
price_dict["Laptop"] = 749.99
print("After updating Laptop price:", price_dict)

# Remove a product by name (handle case when product does not exist)
product_to_remove = "Desk Lamp"
if product_to_remove in price_dict:
    del price_dict[product_to_remove]
    print(f"'{product_to_remove}' removed.")
else:
    print(f"'{product_to_remove}' not found in price_dict. Nothing removed.")

# 3. Print the average price of all products
average_price = sum(price_dict.values()) / len(price_dict)
print(f"Average price of all products: ${average_price:.2f}")

# Extra (optional): Print product with max and min price
max_product = max(price_dict, key=price_dict.get)
min_product = min(price_dict, key=price_dict.get)
print(f"Most expensive: {max_product} (${price_dict[max_product]})")
print(f"Cheapest: {min_product} (${price_dict[min_product]})")
