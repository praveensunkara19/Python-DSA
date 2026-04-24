'''
Input: nums = [1,1,0,1,1,1]
Output: 3
'''
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maxCount = 0
        for i in nums:
            if i == 1:
                count+=1
            else:
                count = 0
            maxCount = max(count, maxCount)
        return maxCount

nums = [1,1,0,1,1,1]
res = Solution().findMaxConsecutiveOnes(nums)
print(res)