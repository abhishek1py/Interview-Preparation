lst = [9, 11, 0, 370, 55, 40, 2]

min_val = lst[0]
max_val = lst[0]

for val in lst:
    if val < min_val:
        min_val = val

    if val > max_val:
        max_val = val

print(f"Min : {min_val} & Max : {max_val}")
print(min(lst), max(lst))