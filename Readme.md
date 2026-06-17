# GenAI Assignment 1 - Python: Data Structures

## File Structure

| File | Task |
|------|------|
| `task1_lists_tuples.py` | Task 1 – Product Collections (Lists & Tuples) |
| `task2_sets.py` | Task 2 – Categories (Sets) |
| `task3_dictionaries.py` | Task 3 – Product Pricing (Dictionaries) |
| `task4_combined.py` | Task 4 – Combined Operations |

## Summary

### Task 1 – Lists & Tuples
- Created a `products` list with 6 product names.
- Created a `sample_product` tuple with `(product_name, price, category)`.
- Printed the 2nd and last item from the list.
- Appended 2 new products and printed the updated list.
- **Extra:** Converted tuple → list → updated price → back to tuple.

### Task 2 – Sets
- Created `categories_set` from a parallel categories list.
- Demonstrated adding a new category and showed duplicates are ignored.
- Checked for category membership using `in` (boolean result).
- **Extra:** Printed total unique categories using `len()`.

### Task 3 – Dictionaries
- Created `price_dict` with 6 product-price entries.
- Added a new product, updated an existing price, and safely removed a product (with existence check).
- Computed and printed the average price using `sum()` and `len()`.
- **Extra:** Found and printed the most expensive and cheapest products using `max()` / `min()`.

### Task 4 – Combined Operations
- Built a `catalog` list of `(product_name, price, category)` tuples from existing data.
- Created `category_to_products` dictionary mapping each category to its product list.
- Found the category with the most products using `max()` with a lambda, and printed all products in it.

## Notes
- No external libraries used (pure Python only).
- All solutions are concise and readable with inline comments.
