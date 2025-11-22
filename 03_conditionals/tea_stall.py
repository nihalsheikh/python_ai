size = input("Enter tea cup size (small/medium/large): ").lower()

print("\n#################################")
print(f"Customer ordered: {size} tea cup")
print("#################################\n")

if size == "small":
	print(f"{size}: Rs. 10")
elif size == "medium":
	print(f"{size}: Rs. 15")
elif size == "large":
	print(f"{size}: Rs. 20")
else:
	print("Unknown cup size")
