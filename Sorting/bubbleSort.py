def bubbleSort(arr) -> int:
    l = len(arr)
    for i in range(l-1,0,-1):
        for j in range(0,i,1):
            if arr[i] < arr[j]:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp
    return arr

arr = [3,5,2,6,10,4]

print(bubbleSort(arr))


# print(sorted(arr))  #pre defined method.




