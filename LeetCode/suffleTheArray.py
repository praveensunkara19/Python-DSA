
def shuffle(nums: list[int], n: int) -> list[int]:
    i = 0
    j = n
    ans = []
    while(i<n):
        ans.extend([nums[i],nums[j]])
        i+=1
        j+=1
    return ans


arr = [1,2,3,4,5,6]
print(shuffle(arr, 3))

        