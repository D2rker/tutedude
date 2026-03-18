# ----------------TASK 1--------------


# list containing 6 strings
products = ["Mobile", "Laptop", "earbuds", "Computer", "Charger", "Cable"]

# tuple containing (name, price, category)
sample_product= ("Mobile", "20000", "Electronic")

# Print the 2nd and last product
print(f"2nd product- {products[1]}")
print(f"Last product- {products[-1]}")

# add 2 product in list & print list
products.append("Webcam")
products.append("USB Hub")
print(products)


# ----------------TASK 2--------------


# create set of categories and ignore duplicate
categories = ["Electronics", "Electronics", "Accessories", "Peripherals", "Peripherals", "Peripherals", "Electronics"]
categories_set = set(categories)
print(categories_set)

# check weather the categories exits in the set
is_electronics_present = "Electronics" in categories_set
print(is_electronics_present)

# get the total number of categories
total = len(categories_set)
print(total)


# ----------------TASK 3--------------


# create dictionaries with 6 entries
price_dict = {
    "Laptop": 80000,
    "Smartphone": 20000,
    "Headphones": 5000,
    "Monitor": 15000,
    "Keyboard": 1500,
    "Mouse": 500
}

# add a new product
price_dict["Webcam"] = 2000

# update a product price
price_dict["Laptop"] = 100000

# remove a product that doesn't exists
Remove_product = "Printer"
if Remove_product in price_dict:
    del price_dict[Remove_product]
    print(f"Removed {Remove_product}.")
else:
    print(f"'{Remove_product}' not found in dictionary.")

# print average price
total_price = sum(price_dict.values())
average_price = total_price / len(price_dict)
print(f"Average price of all products: ${average_price}")

# print products with min & max price
max_product = max(price_dict, key=price_dict.get)
min_product = min(price_dict, key=price_dict.get)

print(f"Most expensive: {max_product} (${price_dict[max_product]})")
print(f"Least expensive: {min_product} (${price_dict[min_product]})")


# ----------------TASK 4--------------



products = ["Laptop", "Smartphone", "Headphones", "Monitor", "Keyboard", "Mouse"]
price_dict = {"Laptop": 80000, "Smartphone": 20000, "Headphones": 5000, "Monitor": 15000, "Keyboard": 1500, "Mouse": 500}
product_categories = ["Computing", "Mobile", "Accessories", "Peripherals", "Peripherals", "Peripherals"]

# Create a list of tuples named 'catalog'
catalog = []
for i in range(len(products)):
    name = products[i]
    item_tuple = (name, price_dict[name], product_categories[i])
    catalog.append(item_tuple)

print(f"Catalog: {catalog}\n")

# Create dictionary mapping category, list of product names
category_to_products = {}
for name, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []  # Initialize list if category is new
    category_to_products[category].append(name)

print(f"Category Mapping: {category_to_products}\n")

# 3. Print products from the category with the most items
top_category = max(category_to_products, key=lambda k: len(category_to_products[k]))

print(f"The category with the most products is '{top_category}'.")
print(f"Products in this category: {category_to_products[top_category]}")