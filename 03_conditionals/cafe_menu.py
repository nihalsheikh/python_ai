customer_order = input("Enter snack to order: ").lower()

print("\n##############################")
print(f"You ordered: {customer_order}")
print("##############################\n")

if customer_order == "cookies" or customer_order == "samosa":
	print("Confirming the order")
else:
	print("Not available")
