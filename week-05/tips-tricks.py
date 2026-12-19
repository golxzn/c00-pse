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


lambda_to_map_and_filter()
