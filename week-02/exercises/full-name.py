
def read_and_print_greeting() -> None:
	full_name: str = input("Enter your full name: ")

	name_sep: int = full_name.find(' ')
	if name_sep == -1:
		print('Hi', full_name)
		return

	first_name: str = full_name[0:name_sep].capitalize()
	last_name : str = full_name[name_sep + 1:].capitalize()

	print('Hi {fname} {lname}'.format(
		fname=first_name,
		lname=last_name
	))

