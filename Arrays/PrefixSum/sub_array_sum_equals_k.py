class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count = 0
        for i in range(0, len(nums)):
            sum = 0
            for j in range(i, len(nums)):
                sum += nums[j]
                if sum == k:
                    count += 1

        return count


nums = [1,2,3]
k = 3

res = Solution().subarraySum(nums, k)
print(res)
