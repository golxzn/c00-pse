
def format_practice() -> None:
	name  : str   = "Isabel"
	height: float = 2.445666
	s     : str   = "Name: {0}, height: {1:.2f}".format(name, height)
	print(s)


def lists_practice() -> None:
	strings: list[str] = ['Hello', 'World', 'Python']

	print(' '.join(strings))
	print(','.join(strings))
	print('\n'.join(strings))
	print('-'.join(strings))
	print(''.join(strings))


def lists_more_practice() -> None:
	L = [1, 2, 2, 3]
	L2 = [4, 5]

	L.append(4)
	last_item = L.pop()
	index = L.index(2)
	count = L.count(2)
	L.extend(L2)
	combined_list = L + L2

	L.insert(1, 2)
	L.remove(2)
	L.pop(2)

	print(last_item, index, count, combined_list)


def dict_practice() -> None:
	birds_count = {
		'kea': 42,
		'weka': 14,
		'kiwi': 56,
	}
	print(birds_count.get('kea'))
	print(birds_count.get('kereru', 99))

dict_practice()

