def Insert_Sort(arr):
    for i in range(1, len(arr)):
        check_value = arr[i]
        j = i-1
        
        while j >= 0 and arr[j] < check_value:
            arr[j + 1] = arr[j]
            j = j -1
        
        arr[j + 1] = check_value
    return arr

arr = [1,2,3,4,5,6]
arr1 = Insert_Sort(arr)
print(arr1)