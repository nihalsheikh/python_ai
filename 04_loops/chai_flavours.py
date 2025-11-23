flavours = ["ginger", "Out of Stock", "mint", "cinnamon", "masala", "Discontinued", "tumeric", "cardamom", "lemon", "black"]

for flavour in flavours:
	if flavour == "Out of Stock": continue
	if flavour == "Discontinued": break
	print(f"available flavour: {flavour}")
