
class Box:
	__slots__ = ( 'length', 'width', 'height' )
	def __init__(self, length: float, width: float, height: float) -> None:
		self.length: float = length
		self.width : float = width
		self.height: float = height

	def calculate_area(self) -> float:
		return self.length * self.width * self.height

	def calculate_perimeter(self) -> float:
		return 4 * (self.length + self.width + self.height)

	def print_dimensions(self) -> None:
		print(f'Length: {self.length}, Width: {self.width}, Height: {self.height}')


box = Box(
	length = 5.0,
	width  = 3.0,
	height = 2.0,
)

print(box.calculate_area())
print(box.calculate_perimeter())
box.print_dimensions()
