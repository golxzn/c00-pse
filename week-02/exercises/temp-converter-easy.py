
def fahrenheit_to_celsius(value: float) -> float:
	return value * (9 / 5) + 32.0


def celsius_to_fahrenheit(value: float) -> float:
	return (value - 32) * (5 / 9)


if __name__ == '__main__':
	print("Note: Fahrenheit temperature starts with F, and Celsius starts with C")

	temperature: str   = input("Enter your temperature: ")
	temp_type  : str   = temperature[0].upper()
	value      : float = float(temperature[1:])

	print(temperature, end=' ')

	if temp_type == 'F':
		print('degrees Fahrenheit is converted to {0:2.2f} Celsius'.format(
			celsius_to_fahrenheit(value)
		))
	elif temp_type == 'C':
		print('degrees Celsius is converted to {0:2.2f} Fahrenheit'.format(
			fahrenheit_to_celsius(value)
		))
	else:
		print('is an invalid temperature format!')


