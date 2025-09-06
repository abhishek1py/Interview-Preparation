print('----------------------------------')

def get_sum_pair(lst, target):
    sum_pair = []
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i]+lst[j] == target:
                # sum_pair.append((lst[i], lst[j]))
                sum_pair.append((i, j))

    return sum_pair


# lst = [8, 7, 2, 5, 3, 1]
lst = [2, 7, 11, 15]

sum_pair = get_sum_pair(lst, 9)
print(sum_pair)

print('----------------------------------')