
with open('assets/demo_file.txt', encoding='utf-8-sig') as file:
	lines: list[str] = file.readlines()

print("Line count:", len(lines))
print("First line:", lines[0].strip())
print()

for idx, line in enumerate(lines[0:5]):
	print(f'{idx:>3} |', line.rstrip())

print()

fairy_words_count: int = 0
for line in lines:
	if 'fairy' in line.lower():
		fairy_words_count += 1

summary: str = f'There are {fairy_words_count} lines with word "Fairy"'
print(summary)

with open('assets/summary.txt', 'w', encoding='utf-8') as file:
	file.write(summary)
	file.write('\n')

