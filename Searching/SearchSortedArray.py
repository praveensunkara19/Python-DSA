class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        l, r = 0, len(nums)-1
        while(l<=r):

            mid = (r+l)//2

            if nums[mid] == target:
                return mid
            
            # left sorted
            elif nums[l] <= nums[mid]:

                if nums[l] <= target and target <=nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:
                if nums[mid]<= target and target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1





nums = [4,5,6,7,0,1,2,3]
target = 0

res = Solution().search(nums,target)
print(res)
