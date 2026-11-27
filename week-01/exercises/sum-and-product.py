
lhs_value: float = float(input('Enter the first number: '))
rhs_value: float = float(input('Enter the second number: '))

values_sum : float = lhs_value + rhs_value
values_prod: float = lhs_value * rhs_value

print() # To separate input lines from output for readibility
print(f'    Sum of {lhs_value} and {rhs_value} is {values_sum:,.2f}')
print(f'Product of {lhs_value} and {rhs_value} is {values_prod:,.2f}')

