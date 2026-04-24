
def mergeSort(arr, l, r):

    if l<r:
        mid = (l+r)//2

        mergeSort(arr,l,mid)
        mergeSort(arr, mid+1,r)

        merge(arr, l, mid, r)

def merge(arr, l, mid, r):
    
    lArr = arr[l:mid+1]
    rArr = arr[mid+1:r+1]

    i,j = 0,0
    k = l

    # compare the elements with in the lArr and rArr then modify the arr
    while(i<len(lArr) and j<len(rArr)):

        if lArr[i] <= rArr[j]:
            arr[k] = lArr[i]
            i +=1
        else:
            arr[k] = rArr[j]
            j+=1

        k +=1

    # add the left over elements with in the lArr and rArr
    while(i<len(lArr)):
        arr[k] = lArr[i]
        i+=1
        k+=1

    while(j<len(rArr)):
        arr[k] = rArr[j]
        j+=1
        k+=1
        

arr = [3,5,2,1,9,7,8,6,4]

mergeSort(arr, 0, len(arr)-1)
print(arr)