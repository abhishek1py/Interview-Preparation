string = "itininiytnnhhn"

freq_count = {char:string.count(char) for char in set(string)}

sort_freq_count = [(key, val) for key, val in sorted(freq_count.items(), key=lambda x:x[1])]

print(freq_count)
print(sort_freq_count)
print(sort_freq_count[-1][0])

# Efficient way:-

max_char = max(freq_count, key=freq_count.get)
print(f"Max occur: ", max_char)