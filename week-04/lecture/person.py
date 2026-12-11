
class Person:
	def __init__(self, name: str, address: str, age: int):
		self.__name   : str = name
		self.address: str = address
		self.age    : int = age

	def describe(self):
		return f"Person({self.__name}, {self.age})"

	def greet(self):
		print("Greetings from the person", self.__name)

	@property
	def name(self) -> str: return self.__name

	@name.setter
	def name(self, value: str) -> None:
		if len(value) == 0:
			raise ValueError('New name must not be empty.')
		self.__name = value


if __name__ == '__main__':
	person1 = Person("Alice", "123 Main St", 30)
	print(person1.describe())
