def findMaxAverage(nums: list[int], k: int) -> float:
        in_avg = 0
        
        
        for i in range(0,len(nums),1):
            if k+i <= len(nums):
                sum = 0
                
                if avg > in_avg:
                    in_avg = avg
                elif avg < 0:
                     return avg

        return in_avg


nums = [-1]
k = 1

print(findMaxAverage(nums,k))
