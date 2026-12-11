from abc import ABC, abstractmethod
from typing import override

class Animal(ABC):
	@abstractmethod
	def sound(self) -> str:
		pass

class Dog(Animal):
	@override
	def sound(self) -> str:
		return "Bark"

class Cat(Animal):
	@override
	def sound(self) -> str:
		return "Meow"

dog = Dog()
print(dog.sound())

cat = Cat()
print(cat.sound())

