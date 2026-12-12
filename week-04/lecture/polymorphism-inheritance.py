from abc import ABC, abstractmethod
from typing import override

class Animal(ABC):
	@abstractmethod
	def sound(self) -> str: pass


class Dog(Animal):
	@override
	def sound(self) -> str: return "Bark"


class Cat(Animal):
	@override
	def sound(self) -> str: return "Meow"


def make_sound(animal: Animal) -> None:
	print(animal.sound())



if __name__ == '__main__':
	dog = Dog()
	cat = Cat()

	make_sound(dog)
	make_sound(cat)
