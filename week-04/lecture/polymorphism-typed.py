
class Dog:
	def sound(self) -> str: return "Bark"


class Cat:
	def sound(self) -> str: return "Meow"


def make_sound(animal: Dog | Cat) -> None:
	# if isinstance(animal, Dog):
	# 	print(animal.sound())
	# elif isinstance(animal, Cat):
	# 	print(animal.sound())

	print(animal.sound())


if __name__ == '__main__':
	dog = Dog()
	cat = Cat()

	make_sound(dog)
	make_sound(cat)
