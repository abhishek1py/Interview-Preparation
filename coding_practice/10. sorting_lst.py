# Short list without using short keywork.
lst = [1, 4, 6, 9, 2, 5]

print(f'Before sorting : {lst}')
size = len(lst)
for i in range(size):
    for j in range(i+1, size):
        if lst[i]>lst[j]:
            lst[i], lst[j] = lst[j], lst[i]

print(f'After sorting : {lst}')