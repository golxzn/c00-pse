from math import pi
from abc import ABC, abstractmethod
from typing import override

class Shape(ABC):
	@abstractmethod
	def area(self) -> float: pass

	def describe(self) -> str:
		return "This is a shape"


class Rectangle(Shape):
	def __init__(self, width: float, height: float):
		self.width : float = width
		self.height: float = height

	@override
	def area(self) -> float:
		return self.width * self.height


class Circle(Shape):
	def __init__(self, radius: float):
		self.radius: float = radius

	@override
	def area(self) -> float:
		return pi * (self.radius ** 2.0)


shapes: list[Shape] = [
	Rectangle(3, 4),
	Circle(5),
]

for shape in shapes:
	print(f"The area of the {type(shape).__name__} is {shape.area()}")
