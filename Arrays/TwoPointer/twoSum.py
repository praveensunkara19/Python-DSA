def twoSumSorted(numbers: list[int], target: int) -> list[int]:
        l=0
        r=len(numbers)-1
        while l < r:
            curr_sum = numbers[l] + numbers[r]
            if curr_sum == target:
                return [l+1, r+1]
            elif curr_sum > target:
                r-=1
            else:
                l+=1
        return []

arr = [2,4,5,7,9,10,12]
target = 12

print(twoSumSorted(arr, target))