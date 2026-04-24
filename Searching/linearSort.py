

def linearSort(arr:list, target:int)->int:

    for i in range(0,len(arr)-1,1):
        if target == arr[i]:
            return i
        

arr = [2,5,7,8,10]
target = 8

result = linearSort(arr, target)
print(result)