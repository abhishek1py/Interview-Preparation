input_str = input('Enter String : ')

# Using slicing.
if input_str == input_str[::-1]:
    print('String is palindrome.')
else:
    print('String not palindrome.')

rev_str = ''
for char in input_str:
    rev_str = char+rev_str

# Using rev string.
if input_str == rev_str:
    print('String is palindrome.')
else:
    print('String not palindrome.')

# Using coparison.

is_palindrome = True
size = len(input_str)

for i in range(size):
    if input_str[i] != input_str[size-i-1]:
        is_palindrome = False

if is_palindrome:
    print('String is palindrome.')
else:
    print('String not palindrome.')


