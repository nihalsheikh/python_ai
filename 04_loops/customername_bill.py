customer_name = ["Harry", "Ronald", "John", "Rick", "Davey"]
bills = [1000, 800, 10000, 7000, 9000]

for (index, customer), bill in zip(enumerate(customer_name, start=1), bills) :
	print(f"{index}: {customer} paid Rs.{bill}")
