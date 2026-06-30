# Course-End Project - Analyzing Customer Orders Using Python
# This program analyzes customer orders using lists, tuples, dictionaries and sets

print("------ Customer Order Analysis ------")
print()

# ----------- Task 1: Store customer orders -----------

# list of customer names
customers = ["Aarav", "Diya", "Kabir", "Anwi", "Rohan", "Sayantika", "Meera", "Vivaan"]

# each order is stored as a tuple (customer, product, price, category)
orders = [
    ("Aarav", "Laptop", 850, "Electronics"),
    ("Aarav", "Mouse", 25, "Electronics"),
    ("Diya", "T-Shirt", 20, "Clothing"),
    ("Diya", "Jeans", 45, "Clothing"),
    ("Kabir", "Headphones", 120, "Electronics"),
    ("Kabir", "Notebook", 8, "Home Essentials"),
    ("Anwi", "Blender", 60, "Home Essentials"),
    ("Anwi", "Jacket", 75, "Clothing"),
    ("Rohan", "Smartphone", 600, "Electronics"),
    ("Rohan", "Charger", 15, "Electronics"),
    ("Sayantika", "Dress", 55, "Clothing"),
    ("Sayantika", "Lamp", 30, "Home Essentials"),
    ("Meera", "Keyboard", 40, "Electronics"),
    ("Meera", "T-Shirt", 20, "Clothing"),
    ("Meera", "Cushion", 18, "Home Essentials"),
    ("Vivaan", "Monitor", 200, "Electronics"),
    ("Vivaan", "Jeans", 45, "Clothing"),
    ("Kabir", "Water Bottle", 12, "Home Essentials"),
    ("Diya", "Earphones", 35, "Electronics"),
]

# dictionary -> key is customer name, value is list of products they bought
customer_products = {}
for order in orders:
    name = order[0]
    product = order[1]
    if name in customer_products:
        customer_products[name].append(product)
    else:
        customer_products[name] = [product]

print("Products bought by each customer:")
for c in customer_products:
    print(c + " -> " + str(customer_products[c]))
print()


# ----------- Task 2: Classify products by category -----------

# dictionary mapping product to its category
product_category = {}
for order in orders:
    product = order[1]
    category = order[3]
    product_category[product] = category

# set of unique categories
categories = set()
for order in orders:
    categories.add(order[3])

print("Available product categories:")
for cat in categories:
    print("- " + cat)
print()


# ----------- Task 3: Analyze customer orders -----------

# calculate total amount spent by each customer
customer_total = {}
for order in orders:
    name = order[0]
    price = order[2]
    if name in customer_total:
        customer_total[name] = customer_total[name] + price
    else:
        customer_total[name] = price

# classify customers based on total spending
customer_type = {}
for name in customer_total:
    total = customer_total[name]
    if total > 100:
        customer_type[name] = "High-value buyer"
    elif total >= 50:
        customer_type[name] = "Moderate buyer"
    else:
        customer_type[name] = "Low-value buyer"


# ----------- Task 4: Generate business insights -----------

# total revenue per category
category_revenue = {}
for order in orders:
    category = order[3]
    price = order[2]
    if category in category_revenue:
        category_revenue[category] = category_revenue[category] + price
    else:
        category_revenue[category] = price

# unique products using a set
unique_products = set()
for order in orders:
    unique_products.add(order[1])

# list comprehension to find customers who bought electronics
electronics_buyers = [order[0] for order in orders if order[3] == "Electronics"]
# remove duplicates by converting to set then back to list
electronics_buyers = list(set(electronics_buyers))

# top 3 highest spending customers using sorting
sorted_customers = sorted(customer_total.items(), key=lambda x: x[1], reverse=True)
top_three = sorted_customers[0:3]


# ----------- Task 5: Organize and display data -----------

print("Customer spending summary:")
for name in customer_total:
    print(name + ": $" + str(customer_total[name]) + " (" + customer_type[name] + ")")
print()

print("Total revenue per category:")
for cat in category_revenue:
    print(cat + ": $" + str(category_revenue[cat]))
print()

print("All unique products sold:")
print(unique_products)
print()

print("Customers who bought Electronics:")
print(electronics_buyers)
print()

print("Top 3 highest spending customers:")
rank = 1
for name, total in top_three:
    print(str(rank) + ". " + name + " - $" + str(total))
    rank = rank + 1
print()

# find customers who bought from more than one category using sets
print("Customers who purchased from multiple categories:")
for name in customers:
    cats_bought = set()
    for order in orders:
        if order[0] == name:
            cats_bought.add(order[3])
    if len(cats_bought) > 1:
        print(name + " bought from " + str(len(cats_bought)) + " categories -> " + str(cats_bought))
print()

# common customers who bought both electronics AND clothing
electronics_set = set()
clothing_set = set()
for order in orders:
    if order[3] == "Electronics":
        electronics_set.add(order[0])
    if order[3] == "Clothing":
        clothing_set.add(order[0])

both = electronics_set.intersection(clothing_set)
print("Customers who bought both Electronics and Clothing:")
print(both)
print()

print("------ End of Analysis ------")
