import textwrap as tw

def is_critical(severity: int) -> bool:
	return severity >= 4

def get_severity(severity: int) -> string:
	if severity <= 1: return 'low'
	if severity <= 2: return 'medium'
	if severity <= 3: return 'high'
	return 'critical'

###############################################################################
#                                 DATA INPUT                                  #
###############################################################################

project_name   : string = input("Enter the project name: ")
bug_ID         : string = input("Enter the bug's ID: ")
bug_description: string = input("Enter the bug's description: ")
bug_severity   : int    = int(input("Enter the bug's severity score (1-5): "))
bug_estimated_fix_hours: float = float(
	input("Enter the bug's estimated fix time (in hours): ")
)

dev_hourly_rate    : flaot = float(input('Enter developer hourly rate: '))
is_bug_reproducible: bool  = (
	input('Is the buf reproducible (yes/no): ').lower() == 'yes'
)

# project_name   : string = "My product"
# bug_ID         : string = "123452"
# bug_description: string = "When we write huge password into bash, it just let us go as a root user"
# bug_severity   : int    = 5
# bug_estimated_fix_hours: float = 10.0
# dev_hourly_rate    : flaot = 50.0
# is_bug_reproducible: bool  = True

bug_severity = max(1, min(5, bug_severity)) # Clamp values
bug_estimated_fix_hours = max(1.0, bug_estimated_fix_hours)

###############################################################################
#                               DATA PROCESSING                               #
###############################################################################

DEVELOPMENT_TO_TESTING_TIME_RATE: float = 0.25
DEVELOPMENT_TIME_MULTIPLIER_RATE: float = 1.0

estimated_development_time_hours: int \
	= bug_estimated_fix_hours * DEVELOPMENT_TIME_MULTIPLIER_RATE
estimated_development_cost      : float \
	= estimated_development_time_hours * dev_hourly_rate

estimated_testing_time_hours    : float \
	= float(bug_estimated_fix_hours) * DEVELOPMENT_TO_TESTING_TIME_RATE
estimated_testing_cost          : float \
	= estimated_testing_time_hours * dev_hourly_rate

estimated_total_cost: float \
	= estimated_development_cost + estimated_testing_cost

###############################################################################
#                                 DATA OUTPUT                                 #
###############################################################################

def print_line(title: str, value: str, line_width: int) -> None:
	print(title, end='')

	title_with_value_width: int = len(title) + len(value) + 1
	if title_with_value_width < line_width:
		print(f'{value:.>{line_width - len(title)}}')
	elif len(value) < line_width:
		print(f'{value: >{line_width - len(value)}}')
	else:
		print()
		for line in tw.wrap(value, width=line_width):
			right_offset: int = line_width
			print(f'{line: >{line_width}}')

OUTPUT_WIDTH: int = 60

is_bug_critical: bool = is_critical(bug_severity)
is_bug_urgent: bool   = is_bug_reproducible and is_bug_critical
status       : string = 'URGENT' if is_bug_reproducible else 'regular'

print()

title_line: string = '-' * ((OUTPUT_WIDTH - len(project_name) - 2) // 2)
print(title_line, project_name, title_line)
print( 'Bug info:')
print_line(' ID', bug_ID, OUTPUT_WIDTH)
print_line(' Description', bug_description, OUTPUT_WIDTH)
print_line(' Severity', get_severity(bug_severity), OUTPUT_WIDTH)
print_line(' Est. fix time', f'{bug_estimated_fix_hours:.1f} hrs', OUTPUT_WIDTH)
print_line(' Reproducible', 'yes' if is_bug_reproducible else 'no', OUTPUT_WIDTH)
print_line(' Status', status, OUTPUT_WIDTH)

print()
print('Estimation expenses:')
print_line(' Development', f'${estimated_development_cost:,.2f}', OUTPUT_WIDTH)
print_line(' Testing', f'${estimated_testing_cost:,.2f}', OUTPUT_WIDTH)
print_line(' TOTAL', f'${estimated_total_cost:,.2f}', OUTPUT_WIDTH)

print()
print('Notes:')
if is_bug_critical:
	print(*tw.wrap("- This bug is CRITICAL!", width=OUTPUT_WIDTH), sep='\n')
if is_bug_urgent:
	print(*tw.wrap("- This bug requires urgent attention!", width=OUTPUT_WIDTH), sep='\n')
if estimated_total_cost > 1000.0:
	print(*tw.wrap("- The total cost is huge!", width=OUTPUT_WIDTH), sep='\n')

print('-' * OUTPUT_WIDTH)

