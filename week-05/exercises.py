import json

class Player:
	__slots__ = ('_name', '_age', '_score')

	def __init__(self, name: str, age: int) -> None:
		self._name : str = name
		self._age  : int = age
		self._score: int = 0

	@property
	def name(self) -> str: return self._name

	@property
	def age(self) -> int: return self._age

	@property
	def score(self) -> int: return self._score

	@score.setter
	def score(self, value: int) -> None:
		self._score = value



class Question:
	__slots__ = ('_prompt', '_answer')

	def __init__(self, prompt: str, answer: str) -> None:
		self._prompt: str = prompt
		self._answer: str = answer

	@property
	def prompt(self) -> str: return self._prompt

	@property
	def answer(self) -> str: return self._answer

	def check(self, answer: str) -> bool:
		return answer.strip().lower() == self._answer.strip().lower()


def load_questions_from_file(path: str) -> list[Question] | None:
	try:
		with open(path, 'r', encoding='utf-8') as file:
			content: dict = json.load(file)

		questions: list[Question] = []
		for question in content:
			questions.append(Question(
				prompt=question['prompt'],
				answer=question['answer'],
			))
		return questions
	except Exception as e:
		print(f'[E] Failed to load file "{path}":', str(e))
		return None


def main() -> int:
	questions: list[Question] | None = load_questions_from_file('questions.json')
	if questions == None: return -1

	print("Welcome to the quiz!")
	player = Player(
		name=input("Please, enter your name: "),
		age=int(input("Please, enter your age: ")),
	)

	print("Great, nice to meet you", player.name)
	print("Let's get started!")

	for idx, question in enumerate(questions, start=1):
		print(f"{idx:3}:", question.prompt)
		answer: str = input("Enter you answer: ")
		player.score += 1 if question.check(answer) else 0
		print()

	print(f"Your score is {player.score}!")

	return 0


if __name__ == '__main__':
	exit(main())

