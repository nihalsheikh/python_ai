order_amount = int(input("Enter order amount: "))

print(f"Order amount: {order_amount}")

delivery_fees = 0 if order_amount > 300 else 30



print(f"Delivery fees is Rs. {delivery_fees}")
