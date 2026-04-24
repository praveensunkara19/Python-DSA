'''
intu: digit extraction
TC: O(log10(n)) -> due to division
SC: O(1)
'''

class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        rev = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x != 0:
            digit = x % 10
            x //= 10

            #Check overflow BEFORE it happens
            if rev > INT_MAX  or rev <INT_MIN:
                return 0

            rev = rev * 10 + digit

        return sign * rev
    


x = -123
res = Solution().reverse(x)
print(res)