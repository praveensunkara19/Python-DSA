
def palindrome(s:str)->bool:

    i = 0
    j = len(s)-1
    while(i<j):  # = not needed coz that letter anyway in the middle if its odd, str is even there will no middle letter.
        if s[i] == s[j]:
            return True
        i+=1
        j-=1

    return False


s = "abbba"


print(palindrome(s))

