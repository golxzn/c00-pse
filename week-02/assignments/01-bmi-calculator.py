
def calc_BMI(weight: float, height: float) -> float:
	return weight / (height * height)


def classification(BMI: float) -> str:
	if BMI < 18.5: return "Underweight"
	if BMI < 24.9: return "Normal"
	if BMI < 29.9: return "Overweight"
	return "Obese"


def main() -> int:
	weight: float = float(input('Please, enter your weight (kg): '))
	height: float = float(input('Please, enter your height (cm): ')) / 100.0

	BMI: float = calc_BMI(weight, height)

	print(f'\nYour BMI is {BMI:.2f} kg/m^2')
	print('Classification:', classification(BMI))

	return 0


if __name__ == '__main__':
	exit(main())
