# Task 2: Categories (Sets)

# Products list with categories for reference
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Webcam"]

# Parallel categories list matching products
categories = ["Electronics", "Accessories", "Accessories", "Electronics", "Audio", "Electronics"]

# 1. Create a set of categories called categories_set
categories_set = set(categories)
print("Categories set:", categories_set)

# 2. Demonstrate adding a new category and show duplicates are ignored
categories_set.add("Software")
print("After adding 'Software':", categories_set)

categories_set.add("Electronics")  # duplicate — will be ignored
print("After adding duplicate 'Electronics':", categories_set)

# 3. Check whether a category exists in the set (boolean result)
print("Is 'Audio' in categories_set?", "Audio" in categories_set)
print("Is 'Furniture' in categories_set?", "Furniture" in categories_set)

# Extra (optional): Total number of unique categories
print("Total unique categories:", len(categories_set))
