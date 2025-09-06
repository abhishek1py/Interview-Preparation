def check_palindrome_num(num):

    # Method-1: Using while loop.
    temp = num
    rev_num = 0
    while temp>0:
        rem = temp%10
        rev_num = rev_num*10+rem

        temp = temp//10
    return num == rev_num

    ## Not recommended.
    # # Method-2: Using split  
    # if num == int(str(num)[::-1]):
    #     return True

    # return False



# Main Program.
print('-'*100)
result = check_palindrome_num(121)
if result:
    print('Number is Palindrome')
else:
    print('Number is not a Palindrome')
print('-'*100)