import math

def area(radius: float|int) -> float:
	return math.pi * radius ** 2

def circumference(radius: float|int) -> float:
	return 2 * math.pi * radius;

if __name__ == '__main__':
	radius: float = 2.0
	circle_area         : float = area(radius)
	circle_circumference: float = circumference(radius)

	print("Area:", circle_area);
	print("Circumference:", circle_circumference);
