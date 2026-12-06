
def iterate_file():
	with open('assets/junk.txt') as file:
		for line in file:
			print(line[0:-1])


def readlines_fn():
	with open('assets/junk.txt') as file:
		lines = file.readlines()

	for line in lines:
		print(line, end='')


def mean_temp():
	mean_temps: list[float] = []
	with open('assets/mean_temprature.txt') as file:
		for line in file:
			data: list[str] = line.split()
			mean_temp: float = float(data[3])
			mean_temps.append(mean_temp)

	print(max(mean_temps))


def process_sunshine(query_columns: dict[str, int]) -> dict[str, list]:
	records: list[str] = []
	result: dict[str, list] = {}
	for name in query_columns:
		result[name] = []

	with open('assets/christchurch_sunshine.csv', encoding='utf-8') as file:
		for line in file:
			if line.strip() == '':
				break;

		for line in file:
			if line.strip() == '':
				break;

			records: list[str] = line.split(',')
			if len(records) == 1:
				continue

			for idx, record in enumerate(records):
				for column in query_columns:
					if column not in record: continue

					query_columns[column] = idx
					break;
			break;

		for line in file:
			records: list[str] = line.split(',')
			if line.strip() == '':
				break;

			for column, idx in query_columns.items():
				result[column].append(records[idx])
	return result


def process_sunshine_testing():
	data: dict[str, list] = process_sunshine({
		'Station': -1,
		'Date': -1,
		'Amount': -1,
		'Period': -1,
	})
	for name, records in data.items():
		print(f'{name}:', records)



def writelines_example():
	lines: list[str] = ['First line', 'Second line', 'Third line']
	with open('assets/without_newlines.txt', 'w', encoding='utf-8') as file:
		file.writelines(lines)

	lines = ['First line\n', 'Second line\n', 'Third line\n']
	with open('assets/with_newlines.txt', 'w', encoding='utf-8') as file:
		file.writelines(lines)


def writing_sunshine_to_new_csv():
	data: dict[str, list] = process_sunshine({
		'Date': -1,
		'Amount': -1,
	})
	dates  : list[str] = data['Date']
	amounts: list[str] = data['Amount']
	records_count: int = min(len(dates), len(amounts))

	with open('assets/sunshine_output.csv', 'w', encoding='utf-8') as file:
		for idx in range(0, records_count):
			date    : str = dates[idx]
			sunshine: float = float(amounts[idx])

			month: int = int(date[4:6])
			day  : int = int(date[6:8])

			file.write(f'{month},{day},{sunshine:.3f}\n')


def intersectoins_sets():
	group_a: set[str] = { "Ana", "Ben" }
	group_b: set[str] = { "Ben", "Chen" }
	print("Intersection:", group_a.intersection(group_b))
	print("       Union:", group_a.union(group_b))
	print("  Difference:", group_a.difference(group_b))
	print("Symetric dif:", group_a.symmetric_difference(group_b))


def our_max(biggest: float, *rest: float) -> float:
	for value in rest:
		if value > biggest:
			biggest = value
	return biggest


def kwarg_demo(**kwargs: int|str):
	print(kwargs)

kwarg_demo(name="lol", age=99)
