import json

DEFAULT_CATEGORIES: List[str] = [
	'Food',
	'Utilities',
	'Entertainment',
	'Transportation',
	'Healthcare'
]

class Entry:
	__slots__ = ['amount', 'description']

	def __init__(self, value: dict):
		self.amount: float = 0.0
		self.description: str = ''
		self.deserialize(value)

	def serialize(self) -> dict:
		return {
			'amount': self.amount,
			'description': self.description,
		}

	def deserialize(self, value: dict) -> bool:
		if 'amount' not in value: return False

		try:
			self.amount = float(value['amount'])
			if 'description' in value:
				self.description = str(value['description'])

			return True

		except Exception as e:
			print('Fatal error: Failed to deserialize entry:', value)
			print('>>>>> ', str(e))
			return False


class CategorizedExpenses:
	def __init__(self, file_name: str):
		self.file_name: str = file_name
		self.categories: dict[str, list] = {}

		self.load_from_file(file_name)

	def load_from_file(self, file_name: str):
		with open(file_name, 'r+') as file:
			data = json.load(file)

		for category, values in data.items():
			self.categories[category] = self.parse(values)


	def parse(self, values: list) -> list[Entry]:
		return [Entry(value) for value in values]


def main() -> int:
	db = CategorizedExpenses('expenses.json')

	return 0


if __name__ == '__main__':
	exit(main())
