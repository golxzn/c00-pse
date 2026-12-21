import json
from pathlib import Path


def input_int_from_range(prompt: str, from_number: int, to_number: int) -> int:
	idx: int = -1
	while idx == -1:
		try:
			idx = int(input(prompt.format(
				from_number=from_number,
				to_number=to_number
			)))
			if idx < from_number or idx > to_number:
				print("Sorry, but the number must be withing a specified range!")
				idx = -1

		except:
			print("Please, enter the number!")

	return idx




class Gift:
	__slots__ = ('name', 'price')

	def __init__(self, name: str, price: float) -> None:
		self.name : str   = name
		self.price: float = price

	def can_afford(self, amount: float) -> bool:
		return self.price <= amount


class Catalog:
	__slots__ = ('_file_path', '_goods')

	def __init__(self, file_path: Path) -> None:
		self._file_path = file_path
		self._goods: list[Gift] = Catalog.load_gifts_from_file(file_path)

	def display(self) -> None:
		if len(self._goods) == 0:
			print("Sorry, there are no goods in the store at the moment!")
			return

		max_width: int = max((len(good.name) for good in self._goods))

		for idx, gift in enumerate(self._goods, start=1):
			print(f'{idx:>3}. {gift.name:<{max_width}} | ${gift.price:3.2f}')

	def select(self) -> Gift:
		goods_count: int = len(self._goods)
		idx: int = input_int_from_range(
			prompt = "Enter the number between {from_number} and {to_number}: ",
			from_number = 1,
			to_number   = goods_count
		)
		return self._goods[idx - 1]

	@staticmethod
	def load_gifts_from_file(file_path: Path) -> list[Gift]:
		goods: list[Gift] = []
		try:
			content: dict = json.loads(file_path.read_text())

			for record in content:
				if 'name' not in record or 'price' not in record:
					print(f'[W] Invalid good format in file "{file_path}"')
					continue

				goods.append(Gift(
					name  = str(record['name']),
					price = float(record['price'])
				))

		except Exception as err:
			print(f'[E] Cannot load gifts from file "{file_path}":', str(err))

		return goods


class Customer:
	__slots__ = ('_name', '_budget', '_basket', '_remaining_budget')

	def __init__(self, name: str, budget: float) -> None:
		self._name  : str   = name
		self._budget: float = budget
		self._basket: dict[Gift, int] = {}
		self._remaining_budget: float = self._budget


	@staticmethod
	def request() -> Customer:
		name: str = ''
		while len(name) == 0:
			name = input('Please, enter your name: ')

		budget: float | None = None
		while budget == None:
			try:
				budget = float(input('Please, enter your budget in $: '))
			except:
				print("Sorry, the amount must be number like 23.40")

		return Customer(name, budget)


	@property
	def name(self) -> str: return self._name

	@property
	def budget(self) -> float: return self._budget

	@property
	def basket(self) -> dict[Gift, int]: return self._basket

	@property
	def remaining_budget(self) -> float: return self._remaining_budget

	def add_to_basket(self, gift: Gift) -> bool:
		if not gift.can_afford(self._remaining_budget):
			return False

		self._remaining_budget -= gift.price
		if gift not in self._basket:
			self._basket[gift] = 1
		else:
			self._basket[gift] += 1

		return True

	def remove_from_basket(self, gift: Gift, count: int = 1) -> None:
		if gift not in self._basket or count <= 0: return

		removed_count: int = count
		if count >= self._basket[gift]:
			removed_count = self._basket.pop(gift)
		else:
			self._basket[gift] -= count

		self._remaining_budget += gift.price * removed_count

	def display_status(self) -> None:
		print(
			f"{self.name}'s budget: ${self.remaining_budget:.2f}/${self.budget:.2f}"
		)

	def display_basket(self) -> None:
		if len(self._basket) == 0:
			print('The basket is empty for now. Please, add some goods!')
			return

		max_width: int = max((len(gift.name) for gift in self._basket))

		total_price: float = 0.0
		for idx, gift in enumerate(self._basket, start=1):
			count: int = self._basket[gift]
			print(f'{idx:>3}. {gift.name:<{max_width}} | ${gift.price:3.2f} X {count}')

			total_price += gift.price * count

		print(f"TOTAL: {total_price:3.2f}")

	def select(self) -> Gift | None:
		goods_count: int = len(self._basket)
		if goods_count == 0:
			return None

		if goods_count == 1:
			return list(self._basket.keys())[0]

		idx: int = input_int_from_range(
			prompt = "Enter the number between {from_number} and {to_number}: ",
			from_number = 1,
			to_number   = goods_count
		)
		return list(self._basket.keys())[idx - 1]





def iteration(
	catalog : Catalog,
	customer: Customer,
) -> bool:
	print("\nSelect your action:")
	print("1. Show the gifts;")
	print("2. Show your basket;")
	print("3. Add a gift to the basket;")
	print("4. Remove a gift from the basket;")
	print("0. Exit shop")
	print()
	customer.display_status()

	cmd_idx: int = input_int_from_range(
		prompt="Enter the number of action ({from_number}-{to_number}): ",
		from_number=0,
		to_number=4,
	)

	match cmd_idx:
		case 0: return False
		case 1: catalog.display()
		case 2: customer.display_basket()
		case 3:
			if not customer.add_to_basket(catalog.select()):
				print("Sorry, but the remaining budget is not enough for this gift!")

		case 4:
			good: Gift | None = customer.select()
			if good == None:
				print("Your basket is already empty!")
				return True

			count: int = 1
			if customer.basket[good] > count:
				print(f'How much items of "{good.name}" do you want to remove?')
				count = input_int_from_range(
					prompt="Input the count of items from {from_number} to {to_number}: ",
					from_number=1,
					to_number=customer.basket[good]
				)

			customer.remove_from_basket(good, count)

	return True


def run(
	catalog : Catalog,
	customer: Customer,
) -> None:
	while iteration(catalog, customer): pass

def main() -> None:
	print("Welcome to the Gift Shop!")
	run(
		catalog  = Catalog(file_path=Path('gifts.json')),
		customer = Customer.request(),
	)
	print("\n===== Happy New Year and see You next tmie! =====")

if __name__ == '__main__':
	main()
