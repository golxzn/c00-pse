def regular_impl(numbers: list[int]) -> None:
	squares: list[int] = []

	for n in numbers:
		squares.append(n ** 2)

	print(squares)

def inline_loop(numbers: list[int]) -> None:
	squares: list[int] = [n ** 2 for n in numbers]
	print(squares)


def inline_if_loop_even(numbers: list[int]) -> None:
	even_squares: list[int] = [
		n ** 2
		for n in numbers
		if n % 2 == 0
	]
	print(even_squares)


def inline_if_loop_odd(numbers: list[int]) -> None:
	odd_squares: list[int] = [
		n ** 2
		for n in numbers
		if n % 2 != 0
	]
	print(odd_squares)


def inline_len_names(names: list[str] = ["Mia", "Alice", "Leo"]) -> None:
	lengths: set[int] = {len(name) for name in names}
	print(lengths)


def inline_make_dict(scores: list[int] = [45, 72, 60]) -> None:
	passing: dict[int, str] = {
		score: "Pass"
		for score in scores
		if score >= 50
	}
	print(passing)


def zipping(names: list[str] = ["Mia", "Leo"], scores: list[int] = [72, 60]) -> None:
	grades: dict[str, int] = { name: score for name, score in zip(names, scores) }
	print(grades)


def dict_merge(
	defaults: dict = {"mode": "live", "retries": 2},
	override: dict = {"mode": "test"}
) -> None:
	config: dict = {**defaults, **override}
	print(config)


def merge_and_filter(
	scores : dict[str, int] = {"Mia": 48, "Leo": 71},
	updates: dict[str, int] = {"Mia": 56, "Leo": 45}
) -> None:
	passed: dict[str, int] = {
		name: score
		for name, score in {**scores, **updates}.items()
		if score >= 50
	}
	print(passed)


def pair_values_by_pos_with_zip(
	names : list[str] = ["Mia", "Leo"],
	scores: list[int] = [72, 60]
) -> None:
	print(list(zip(names, scores)))

	for name, score in zip(names, scores):
		print(name, score)


def strict_zipping(
	names : list[str] = ["Mia", "Leo"],
	scores: list[int] = [72]
) -> None:
	print(list(zip(names, scores)))
	print(list(zip(names, scores, strict=True)))


def pair_names_and_scores(
	names : list[str] = ["Mia", "Leo", "Ana"],
	scores: list[int] = [72, 85]
) -> None:
	for idx, (name, score) in enumerate(zip(names, scores), start=1):
		print(idx, name, score)


def lambda_to_map_and_filter(
	scores: list[int] = [45, 60, 72]
) -> None:
	adjusted: list[int] = list(map(lambda n: n + 5, scores))
	print(adjusted)

	passing: list[int] = list(filter(lambda n: n >= 60, scores))
	print(passing)


def sort_students_by_rank(
	scores : list[tuple[str, int]] = [("Mia", 60), ("Leo", 72), ("Ana", 80)],
) -> None:
	ranked = sorted(
		scores,
		key=lambda row: row[1],
		reverse=True,
	)
	print(ranked)


def sort_students_by_rank_filtered(
	scores : list[tuple[str, int]] = [("Mia", 30), ("Leo", 72), ("Ana", 80)],
) -> None:
	ranked = sorted(
		filter(lambda row: row[1] >= 50, scores),
		key=lambda row: row[1],
		reverse=True,
	)
	print(ranked)


from typing import Callable, Generator

def capturing_lambda_values() -> None:
	multipliers: list[Callable] = []

	for factor in [2, 3]:
		multipliers.append(lambda n, f=factor: n * f)

	print([fn(10) for fn in multipliers])


def oops_lambda_capture() -> None:
	actions=[]
	for n in range(3):
		actions.append(lambda: n) # IT should be lambda n=n: n

	print([fn() for fn in actions])


def count_up_to(number: int) -> Generator[int]:
	for number in range(1, number + 1):
		yield number


def generator_test() -> None:
	counter: Generator = count_up_to(4)
	print(next(counter))
	print(next(counter))
	print(next(counter))
	print(next(counter))


def count_forever() -> Generator[int]:
	idx: int = 1
	while True:
		yield idx
		idx += 1


def check_count_forever() -> None:
	counter: Generator = count_forever()
	for _ in range(3):
		print(next(counter))

def too_huge() -> None:
	from sys import getsizeof

	values = [n for n in range(10_000)]
	stream = (n for n in range(10_000))

	print(getsizeof(values), getsizeof(stream))

def datetime_format() -> None:
	from datetime import date

	due = date(2026, 12, 10)
	print(f"Due: {due:%d/%m/%Y}")


def format_things() -> None:
	name    : str = "Tea"
	price   : float = 4.5
	discount: float = 0.2

	print(f'{name:>6}: ${price:>3.2f} (Discount: {discount:0.0%})')


def process_students(
	names : list[str] = ["Mia", "Leo", "Ana", "Tui"],
	scores: list[int] = [72, 40, 80, 50],
) -> None:
	result: filter[tuple[str, int]] = filter(
		lambda row: row[1] >= 50,
		sorted(zip(names, scores), key=lambda row: row[1], reverse=True)
	)

	for idx, (name, score) in enumerate(result, start=1):
		print(f'{idx:>3}. {name}: {score}')

