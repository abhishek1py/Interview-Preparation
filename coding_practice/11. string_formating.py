input = "the sky is blue"
output = "blue is sky the"


print(" ".join(input.split()[::-1]))

# Remove punctuations except space.
string = "/*apples are & found% only @red & green"

print(string)

res = ""
for char in string.lower():
    if (char >= "a" and char <="z") or char == " ":
        res+=char

print(f"With puncs : ", string)
print(f"Without punc : ", res)
print(f"Lower stri : ", string.lower())