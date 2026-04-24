
def binarySearch(f, r, arr, target):

    mid = (f+r)//2

    if target < arr[mid]:
        return binarySearch(0,mid, arr, target)

    elif target > arr[mid]:
        return binarySearch(mid, r, arr, target)

    else:
        return mid


arr = [2,5,7,8,10]
target = 5




result = binarySearch(0, len(arr)-1, arr, target)
print(result)