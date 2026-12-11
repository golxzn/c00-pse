
def calculate_area(length: float, width: float, height: float) -> float:
	return length * width * height


def calculate_perimeter(length: float, width: float, height: float) -> float:
	return 4 * (length + width + height)


def print_dimensions(length: float, width: float, height: float) -> None:
	print(f'Length: {length}, Width: {width}, Height: {height}')


length: float = 5.0
width : float = 3.0
height: float = 2.0

print(calculate_area(length, width, height))
print(calculate_perimeter(length, width, height))
print_dimensions(length, width, height)
