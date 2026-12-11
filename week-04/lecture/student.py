from lecture.person import Person

class Student(Person):
	def __init__(self, name: str, address: str, age: int, student_id: str):
		super().__init__(name, address, age)
		self.student_id: str = student_id
		self.courses: set[int] = set()

	def greet(self) -> None:
		print("Hi,", self.name)

	def enroll_in_curse(self, curse_code: int) -> None:
		self.courses.add(curse_code)

if __name__ == '__main__':
	person1 = Student("Bob", "456 Main St", 20, "S123456")
	print(person1.greet())
