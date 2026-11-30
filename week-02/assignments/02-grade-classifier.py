
DEFAULT_PROMPT: str = 'Enter your scores, separated by comma: '


def input_scores(prompt: str = DEFAULT_PROMPT) -> list[int]:
	scores_list: str = input(prompt)
	return [int(score) for score in scores_list.split(',')]


def classify_score(score: int) -> str:
	if score < 60: return 'F'
	if score < 70: return 'D'
	if score < 80: return 'C'
	if score < 90: return 'B'
	return 'A'


def classify_scores(scores: list[int]) -> None:
	for score in scores:
		print(f'Score "{score}" is {classify_score(score)}')


def main() -> int:
	classify_scores(input_scores())
	return 0


if __name__ == '__main__':
	exit(main())

