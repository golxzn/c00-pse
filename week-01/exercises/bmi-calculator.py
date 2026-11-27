
def get_body_mass_index_description(bmi: float) -> string:
	if bmi <= 18.5: return "underweight"
	if bmi <= 24.9: return "normal"
	if bmi <= 29.9: return "overweight"
	if bmi <= 39.9: return "obese"
	return "morbidly obese"

print('Welcome to the BMI Calculator!')

weight: float = float(input('Please, enter your weight (kg): '))
height: float = float(input('Please, enter your height ( m): '))

BMI: float = weight / (height ** 2)

print(f'\nYour BMI is {BMI:.1f}, which is',
	get_body_mass_index_description(BMI)
)

