# AI USE: Debugger (helped fix exercise, 3, 5, 7, 8)

# REFLECTION
#
# Q1: In the real world, I would use .get() when the key missing is normal and expected such as optional feilds, I would use brackets when a key is required and one missing would cause an error such as a required field in a form.

# Q2:It works simular to an Excel PivotTable or SUMIF function. It allows you to group and summarize data by category, making it easy to see totals for each group without having to manually calculate them. Python is better at handeling larger amounts of data because there is no row limit meaning there would be no slowdowns when hitting it. Python is also more reuseable because you can rerun the code on new data instead of rebuilding the pivot by hand.


# Exercise 1
print("Exercise 1")
customer = {"name": "Alice", "email": "alice@example.com", "tier": "gold", "ytd_spend": 1250.75}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# Exercise 2
print("\nExercise 2")
customer["phone"] = "555-123-4567"
print(customer)
customer["tier"] = "platinum"
print(customer)
del customer["email"]
print(customer)

# Exercise 3
print("\nExercise 3")
print(customer.get("email", "no email on file"))  # returns the default, no crash
try:
    print(customer["email"])
except KeyError:
    print("KeyError: 'email' is not in the dictionary")

# Exercise 4
print("\nExercise 4")
for key, value in customer.items():
    print(f"{key}: {value}")
for key in customer:
    print(key)
# Looping a dict directly gives only the keys. .items() gives (key, value) pairs.

# Exercise 5
print("\nExercise 5")
tier_discounts = {"bronze": 0, "silver": .05, "gold": .10, "platinum": .15}
tier = customer["tier"]
rate = tier_discounts.get(tier, 0)  # default 0 if tier is unknown
price = 200 * (1 - rate)
print(f"{tier} | {rate:.0%} | ${price:.2f}")

# Exercise 6
print("\nExercise 6")
customers = [
    {"name": "Alice", "tier": "platinum"},
    {"name": "Bob", "tier": "silver"},
    {"name": "Carla", "tier": "gold"},
]
for c in customers:
    discount = 300 * tier_discounts.get(c["tier"], 0)
    print(f"{c['name']} | {c['tier']} | ${discount:.2f}")

# Exercise 7
print("\nExercise 7")
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}
for name, info in catalog.items():
    if info["stock"] < 20:
        print(f"LOW STOCK: {name} ({info['stock']} left)")

# Exercise 8
print("\nExercise 8")
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]
summary = {}
for t in transactions:
    summary[t["region"]] = summary.get(t["region"], 0) + t["amount"]  # running total per region
for region in sorted(summary):
    print(f"{region}: {summary[region]}")