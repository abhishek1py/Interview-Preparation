my_dict = {200:'Banana', 500:'Chiku', 100:'Apple', 300:'Papaya'}

# Sort by Kyes.
print('----------------------------------')
print('Before sorted.')
print(my_dict)

new_dict = {}
for i in sorted(my_dict.keys()):
    new_dict[i] = my_dict[i]
print('After sorted:')
print(new_dict)

dict_com = {i:my_dict[i] for i in sorted(my_dict.keys())}
print(dict_com)
print('----------------------------------')
# Sort by values.
# data.items() : [('banana', 3), ('apple', 4), ('pear', 1), ('orange', 2)]

data = [('banana', 3, 100), ('apple', 4, 200), ('pear', 1, 500), ('orange', 2, 400)]

values_sort = {key:val for key, val in sorted(my_dict.items(), key=lambda x:x[1])}
values_sort = {key:val for key, val in sorted(my_dict.items(), key=lambda x:x[0])}
print(values_sort)
# sorted_data = [i for i in sorted(data, key=lambda x:x[0])] # sort by index-0
# sorted_data = [i for i in sorted(data, key=lambda x:x[1])] # sort by index-1
sorted_data = [i for i in sorted(data, key=lambda x:x[2])] # sort by index-2
print('Sorted data : ', sorted_data)
print('----------------------------------')