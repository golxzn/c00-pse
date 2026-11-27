
full_name: string = input("Enter your full name: ")

name_sep: int = full_name.find(' ')
if name_sep == -1:
	print('Hi', name)
	exit(0)

first_name: string = full_name[0:name_sep].capitalize()
last_name : string = full_name[name_sep + 1:].capitalize()

print('Hi {fname} {lname}'.format(
	fname=first_name,
	lname=last_name
))
