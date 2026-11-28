
def fahrenheit_to_celsius(value: float) -> float:
	return value * (9 / 5) + 32.0


def celsius_to_fahrenheit(value: float) -> float:
	return (value - 32) * (5 / 9)


def input_temperature() -> tuple[string, string, float]:
	print("Note: Fahrenheit temperature starts with F, and Celsius starts with C")

	temperature: string = input("Enter your temperature: ")
	try:
		temp_type: string = temperature[0].upper()
		value    : float  = float(temperature[1:])
	except:
		return (temperature, '', 0.0)

	return (temperature, temp_type, value)


def convert_and_print_temperature(temp: string, temp_type: string, value: float) -> None:
	print(temp, end=' ')
	match temp_type:
		case 'F':
			print('degrees Fahrenheit is converted to {0:2.2f} Celsius'.format(
				celsius_to_fahrenheit(value)
			))

		case 'C':
			print('degrees Celsius is converted to {0:2.2f} Fahrenheit'.format(
				fahrenheit_to_celsius(value)
			))

		case _:
			print('is an invalid temperature format!')


if __name__ == '__main__':
	temp, temp_type, value = input_temperature()
	convert_and_print_temperature(temp, temp_type, value)

