device_status = "active"

temperature = 36

if device_status == "active":
	if temperature > 35:
		print("WARNING: High Temperature Alert!")
	else:
		print("Temperature Normal")
elif device_status == "off":
	print("Device is offline")
else:
	print("Device status unknown")
