def check_palindrome(strn:str):
    if len(strn)<=1:
        return True

    # elif len(strn)%2!=0:
    #     return False

    # # Method-1: Split Method
    # if strn == strn[::-1]:
    #     return True
    # return False

    # method-2
    # rev_strn = ''
    # for char in strn:
    #     rev_strn=char+rev_strn
    
    # if strn == rev_strn:
    #     return True
    # else:
    #     return False


    # # Method-3: By Using Indixing.  
    # size = len(strn)
    # # for i in range(size): # o(n)
    # for i in range(size//2): # o(logn)
    #     if strn[i] != strn[size-i-1]:
    #         return False
    # return True

    # # Method-4: By Using Inbuild method.  
    # rev_string = ''.join(reversed(strn))
    # if strn == rev_string:
    #     return True

    # return False

    # Method-5: Using While Loop, Two pointer approach.
    first = 0
    last = len(strn)-1

    while first<last:
        if strn[first] != strn[last]:
            return False
        first+=1
        last-=1

    return True

# Main Program
print('-'*100)

# Palindrom for string.
strn = 'wnitinw'
result = check_palindrome(strn)
if result:
    print('String is palindrome')
else:
    print('String is not palindrome')

print('-'*100)