class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        res = 0
        while(l<=r):
            m = l + ((r-l) // 2) #edge case, to check overflow, else it might 
            # print(m)

            if m**2 > x:
                r = m - 1

            elif m**2 < x:
                l = m + 1
                res = m

            else:
                return m
            
        return res






x = 7
res = Solution().mySqrt(x)
print(res)
