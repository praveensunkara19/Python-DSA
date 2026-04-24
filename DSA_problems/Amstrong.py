'''
intuition: 371 -> 3^3 + 7^3 + 1^3 = 371
           1634 -> 1^4 + 6^4 + 3^4 + 4^4
TC: log(n)
SC: O(1)
'''

def ams(x):

    i = len(str(x))  #getting the length of the numbers, O(1)

    sum = 0
    temp = x
    while temp>0:
        digit = temp%10
        sum = sum + digit**i
        temp//=10

    return x == sum

res = ams(1634)
print(res)


