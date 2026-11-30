from typing import (
	Any,
	Callable
)
import json

DEFAULT_CATEGORIES: list[str] = [
	'Food',
	'Utilities',
	'Entertainment',
	'Transportation',
	'Healthcare'
]

class Entry:
	__slots__ = ['amount', 'description']

	def __init__(self, value: dict | None):
		self.amount: float = 0.0
		self.description: str = ''
		if value is not None:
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

		for category in DEFAULT_CATEGORIES:
			if category not in self.categories:
				self.categories[category] = []

		self.load()

	def get_total_for(self, category: str) -> float:
		total: float = 0.0
		for record in self.categories.get(category, []):
			total += record.amount
		return total


	def get_averange_for(self, category: str) -> float:
		records_count: int = len(self.categories.get(category, []))
		if records_count == 0: return 0.0

		return self.get_total_for(category) / float(records_count)


	def load(self) -> bool:
		try:
			with open(self.file_name, 'r+') as file:
				data = json.load(file)

			return self.deserialize(data)

		except Exception as e:
			print("Warning:", e)

		return False

	def save(self) -> bool:
		try:
			content: dict = self.serialize()

			with open(self.file_name, 'w+') as file:
				file.write(json.dumps(content, indent='  '))

			return True
		except Exception as e:
			print("Error:", e)

		return False

	def deserialize(self, json_data: Any) -> bool:
		for category, values in json_data.items():
			self.categories[category] = [Entry(value) for value in values]

		return True

	def serialize(self) -> dict:
		out: dict = {}
		for category in self.categories:
			records: list = self.categories[category]
			out[category] = [record.serialize() for record in records]

		return out


class Command:
	__slots__ = ['description', 'handler']

	def __init__(self, handler: Callable, description: str):
		self.description: str      = description
		self.handler    : Callable = handler

	def execute(self, db: CategorizedExpenses, params: str) -> bool:
		return self.handler(db, params.strip())


def print_help(commands: dict[str, Command]):
	print("Available commands:")
	print(f'- {"help":>10}: Show this message')

	for name, command in commands.items():
		print(f'- {name:>10}:', command.description)



def cmd_add(db: CategorizedExpenses, params: str) -> bool:
	entry = Entry(None)
	category   : str = ''
	try:
		category, string_value, entry.description = params.split(' ', 2)
		entry.amount      = float(string_value.strip())
	except Exception as e:
		print(f'Error: Invalid parameters ({params}) for add command:', e)
		return False

	if category not in db.categories:
		print(f'Error: Category "{category}" does not exist')
		return False

	db.categories[category].append(entry)
	return True


def cmd_save(db: CategorizedExpenses, params: str) -> bool:
	if len(params) != 0: db.file_name = params
	return db.save()


def cmd_load(db: CategorizedExpenses, params: str) -> bool:
	if len(params) != 0: db.file_name = params
	return db.load()


def cmd_list(db: CategorizedExpenses, params: str) -> bool:
	if len(params) == 0:
		print("List of categories:")
		for name, records in db.categories.items():
			print(f' - {name} ({len(records)} records)')
		print()
		return True

	if params not in db.categories:
		print(f'Error: Category "{params}" does not exist')
		return False

	print("List of records in", params, "category:")
	for idx, record in enumerate(db.categories[params]):
		print(f'{idx + 1:>3}: {record.amount:5.2f}', end='')
		if len(record.description) != 0:
			print(' -', record.description)
		else:
			print()

	return True


def cmd_total(db: CategorizedExpenses, params: str) -> bool:
	total: float = 0.0

	if len(params) == 0:
		for records in db.categories.values():
			for record in records:
				total += record.amount

		print(f'Total of all categories: {total:.2f}')
		return True

	if params not in db.categories:
		print(f'Error: Category "{params}" does not exist')
		return False

	total = db.get_total_for(params)

	print(f'Total of category {params}: {total:.2f}')
	return True


def cmd_averange(db: CategorizedExpenses, params: str) -> bool:
	averange_amount: float = 0.0

	if len(params) == 0:
		total_records: int = 0
		for records in db.categories.values():
			total_records += len(records)
			for record in records:
				averange_amount += record.amount

		if total_records != 0:
			averange_amount /= total_records

		print(f'Averange of all categories: {averange_amount:.2f}')
		return True

	if params not in db.categories:
		print(f'Error: Category "{params}" does not exist')
		return False

	averange_amount = db.get_averange_for(params)
	print(f'Averange of category {params}: {averange_amount:.2f}')

	return True


def cmd_exit(db: CategorizedExpenses, params: str):
	exit(0)


def main() -> int:
	db = CategorizedExpenses('expenses.json')
	db.file_name = 'expenses-test.json'
	db.save()

	commands: dict[str, Command] = {
		"add": Command(cmd_add, "Add record to the category. Usage: add <category> <amount> [<description>]"),
		"load": Command(cmd_add, "Save records to the file. Usage: save [<file_name>]"),
		"save": Command(cmd_add, "Save records to the file. Usage: save [<file_name>]"),
		"list": Command(cmd_list, "List all records in the category. Usage: list [<category>]"),
		"total": Command(cmd_total, "Calculate total for the category. Usage: total [<category>]"),
		"averange": Command(cmd_averange, "Calculate averange for the category. Usage: averange [<category>]"),
		"exit": Command(cmd_exit, "Shutdown the application"),
	}

	while True:
		command: str = input("> ")
		arguments: str = ''
		if command.find(' ') != -1:
			command, arguments = command.split(' ', 1)

		command = command.lower()
		if command not in commands:
			print_help(commands)
			continue

		if not commands[command].execute(db, arguments):
			print(f'Failed to run command "{command}"')


if __name__ == '__main__':
	exit(main())
