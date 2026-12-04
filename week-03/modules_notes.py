import math

print(math.pi)
print(math.sqrt(23.456))


from geometry import circle

def main():
	radius: float = 3.0
	circle_area         : float = circle.area(radius)
	circle_circumference: float = circle.circumference(radius)

	print("Area:", circle_area);
	print("Circumference:", circle_circumference);


if __name__ == '__main__':
	main()
