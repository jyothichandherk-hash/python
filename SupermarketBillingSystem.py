
# Supermarket Billing System

products = []

# Store five product records
for i in range(5):
    print("\nEnter Product", i + 1)

    name = input("Enter product name: ")
    price = float(input("Enter unit price: $"))
    quantity = int(input("Enter purchased quantity: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)

# Calculate shopping bill
total_bill = 0

print("\n------ PRODUCT BILL ------")

for product in products:
    total_price = product["price"] * product["quantity"]
    total_bill += total_price

    print("Product:", product["name"])
    print("Unit Price: $", product["price"])
    print("Quantity:", product["quantity"])
    print("Total Price: $", total_price)
    print("--------------------------")

# Apply discount
if total_bill >= 200:
    discount = total_bill * 0.10
elif total_bill >= 100:
    discount = total_bill * 0.05
else:
    discount = 0

# Calculate final payable amount
final_amount = total_bill - discount

# Display final bill
print("\n------ FINAL BILL ------")
print(f"Total Bill: ${total_bill:.2f}")
print(f"Discount Amount: ${discount:.2f}")
print(f"Final Payable Amount: ${final_amount:.2f}")
