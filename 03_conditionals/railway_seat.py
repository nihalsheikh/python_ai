seat_type = input("Enter seat type (sleeper/AC/general/luxury): ").lower()

match (seat_type):
	case "sleeper":
		print("Non-AC coach with Reserved Sleeper seat")

	case "ac":
		print("AC coach with Reserved Sleeper seat with curtains and 5 other traveler")

	case "general":
		print("No seat, general coach for all travelers")

	case "luxury":
		print("AC coach with Reserved Sleeper seat with blanket, pillow and curtains and 1 other traveler")

	case _:
		print("Invalid seat type")
