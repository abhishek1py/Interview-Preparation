print('+'*100)
"""
    The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding ones,
    usually starting with 0 and 1. So, the sequence begins: 0, 1, 1, 2, 3, 5, 8, 13
"""


def febo_series_using_for(n):    
    a, b = 0, 1
    for i in range(n):
        print(a)
        a, b = b, a+b

# Call a function.
febo_series_using_for(10)

print('-'*100)

# Function to generate Fibonacci series using recursion
def febo_series_using_recursion(n):
    if n<=1:
        return n

    return febo_series_using_recursion(n-1)+febo_series_using_recursion(n-1)    

# Handle invalid input here before calling a function.
febo_series_using_for(10)

print('-'*100)

# Function to generate Fibonacci series using generator.

def febo_series_using_generator(n):
    a, b = 0, 1

    for i in range(n):
        yield a
        a, b = b, a+b
# Infinite series
def febo_series_using_generator_inf():
    a, b = 0, 1

    while True:
        yield a
        a, b = b, a+b

gen = febo_series_using_generator(5)
# print(gen, type(gen))

# for i in gen:
#     print(i, end=', ')

# print()


fibo = febo_series_using_generator_inf()
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))
# print(next(fibo))




























print('+'*100)