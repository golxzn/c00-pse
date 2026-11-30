from abc import abstractmethod


DEFAULT_DATABASE_PATH: str = 'books-database.txt'
INTRODUCTION: str = '''
Welcome to the Book Management Tool.
Use 'help' command to see what it can do.
'''


class BooksDatabase:
	def __init__(self, file_path: str):
		self.file_path: str = file_path
		self.records: dict[str, str] = BooksDatabase._load_from_file(file_path)

	def add(self, title: str, author: str) -> bool:
		if len(title) == 0 or len(author) == 0: return False
		if title in self.records: return False

		self.records[title] = author
		return True

	def remove(self, title: str) -> bool:
		if title in self.records:
			del self.records[title]
			return True

		return False

	def search(self, text: str) -> tuple[str, str] | None:
		if text in self.records:
			return (text, self.records[text])

		lower_text: str = text.lower()
		for title, author in self.records.items():
			if title.lower().find(lower_text) != -1:
				return (title, author)

		return None

	def save(self) -> bool:
		try:
			with open(self.file_path, 'w+') as file:
				for title, author in self.records.items():
					file.write(f'{title},{author}\n')
			return True
		except:
			print(f'Fatal error: cannot save database into "{self.file_path}" file')
			return False

	@staticmethod
	def _load_from_file(file_path: str) -> dict[str, str]:
		try:
			with open(file_path, 'r+') as file:
				records: dict[str, str] = {}
				for line in file.readlines():
					title, author = line.split(',')
					records[title.strip()] = author.strip()
				return records
		except:
			return {}


class DatabaseCommand:
	def __init__(self, database: BooksDatabase):
		self.database = database

	@abstractmethod
	def description(self) -> str:
		return ''

	@abstractmethod
	def execute(self, arguments: str) -> bool:
		return False


class AddCommand(DatabaseCommand):
	def description(self) -> str:
		return "Usage: 'ADD <title>,<author>'"

	def execute(self, arguments: str) -> bool:
		title, author = arguments.split(',')
		return self.database.add(title.strip(), author.strip())


class RemoveCommand(DatabaseCommand):
	def description(self) -> str:
		return "Usage: 'REMOVE <title>'"

	def execute(self, arguments: str) -> bool:
		return self.database.remove(arguments.strip())


class SearchCommand(DatabaseCommand):
	def description(self) -> str:
		return "Usage: 'SEARCH <title>'"

	def execute(self, arguments: str) -> bool:
		title: str = arguments.strip()
		found: tuple[str, str] | None = self.database.search(title)
		if found is None:
			print(f'Sorry, cannot find a book with title like "{title}"')
			return True

		author, title = found
		print(f'Found:\n\tauthor: "{author}"\n\ttitle: "{title}"')
		return True


class SaveCommand(DatabaseCommand):
	def description(self) -> str:
		return "Usage: 'SAVE'"

	def execute(self, arguments: str) -> bool:
		return self.database.save()


class ListCommand(DatabaseCommand):
	def description(self) -> str:
		return "Usage: 'LIST'"

	def execute(self, arguments: str) -> bool:
		print(f'\nDatabase records ({len(self.database.records)} records)')
		for title, author in self.database.records.items():
			print(f'- "{title}" by {author}')
		print()
		return True


def print_help(commands: dict[str, DatabaseCommand]) -> None:
	print("Available commands:")
	for name, command in commands.items():
		print(f'- {name:>10}:', command.description())

	print(f'- {"HELP":>10}: Show this message')
	print(f'- {"EXIT":>10}: Shutdown the application')


def main() -> int:
	db = BooksDatabase(file_path = DEFAULT_DATABASE_PATH)
	commands: dict[str, DatabaseCommand] = {
		"ADD": AddCommand(db),
		"REMOVE": RemoveCommand(db),
		"SEARCH": SearchCommand(db),
		"LIST": ListCommand(db),
		"SAVE": SaveCommand(db),
	}

	print(INTRODUCTION)

	running: bool = True
	while running:
		command: str = input("Enter your command: ").strip()
		arguments: str = ''
		if command.find(' ') != -1:
			command, arguments = command.split(' ', 1)

		command = command.upper()

		match command:
			case 'EXIT':
				running = False
				continue

			case 'HELP':
				print_help(commands)
				continue

		if command not in commands:
			print_help(commands)
			continue

		if not commands[command].execute(arguments):
			print(f'Failed to run command "{command}"')
		else:
			# @todo think about it: It's weird to see SUCCESS when you didn't find
			# a record
			print('Success\n')

	return 0


if __name__ == '__main__':
	exit(main())

