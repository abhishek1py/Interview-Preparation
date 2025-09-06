"""
A generator is a special function that produces values one at a time, 
without needing to store the entire sequence in memory, 
which makes it perfect for working with large datasets or infinite sequences.
"""

"""
There are two main ways to create a generator:
1. Using Generator Functions:
    A generator function uses yield to give one value at a time, 
    pauses after each value, and picks up where it left off when called again.

2. Using Generator Expressions:
    A generator expression is a one-line generator that uses parentheses () to produce values one by one,
    without storing them in memory. It's similar to list comprehension, but uses parentheses instead of square brackets.


-------------------- Tuple Comprehension ---------------.
In Python, there is no direct syntax for "tuple comprehension" in the same way that list, 
set, or dictionary comprehensions exist. This is primarily due to the immutable nature of tuples.
However, a similar effect can be achieved by combining a generator expression with the tuple() constructor.




"""

# def infinite_sequence():
#     n = 0
#     while True:
#         yield n
#         n += 1

def generate_nums(n):
    for i in range(n):
        yield i

# Generator using function.
# gen = generate_nums(5)
# print(gen, type(gen))

# Generator using Expression.
gen = (i for i in range(5))
print(gen, type(gen))

# for i in gen:
#     print(i)

# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen)) # StopIteration

try:
    print(next(gen))
    print(next(gen))
    print(next(gen))
    print(next(gen))
    print(next(gen))
    print(next(gen))
    # print(next(gen)) # StopIteration
except StopIteration:
    print('No more Items.')