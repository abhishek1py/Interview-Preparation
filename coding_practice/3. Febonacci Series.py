def febo_series(num):
    first = 0
    second = 1

    # series = []
    # # Method-1: Using for loop.
    # for i in range(num):
    #     series.append(first)
    #     first, second = second, first+second
    # return series
    # series = []

    # Method-2: Using while loop.
    print(first)
    for i in range(num):
        first, second = second, first+second
        print(first)

    


# Main Program.
print('-'*100)
result = febo_series(3)
print(result)
print('-'*100)