
def printing():
	print("Hello, world!")
	print("one", "two", "three")
	print("one", "two", sep='-')
	print("Hello", end='!')


def input_func():
	name: str = input("Enter you name: ")
	print("Hello", name)


def some_thing():
	item1, item2, item3 \
		= (20, 30, 40)

	total = (
		item1 * 2 +
		item2 * 2 +
		item3 * 2
	)
	print(total)


def averange_thing():
	test1, test2, test3 = [float(value) \
		for value in input('Enter 3 numbers: ').split()]

	sum_score = (test1 + test2 + test3)
	averange_score = sum_score / 3.0

	print()
	print(f'     Sum: {sum_score: .2f}')
	print(f'Averange: {averange_score: .2f}')


def formatting():
	name = "Johnny"
	print(f"Hello {name}!")

	pi = 3.1415926535
	precision = 4
	print(f"{pi:.{precision}f}")
	# 0.8567 -> .1% -> 85.6%
	# ,.2f will add commas for thousands 1,234,567

	number = 123456
	print(f'{number:,d}') # 123,456


formatting()
