def merge_sort(arr, start, end):
    if start < end:
        mid = (start + end) // 2
        merge_sort(arr, start, mid)
        merge_sort(arr, mid + 1, end)
        merge(arr, start, mid, end)
        
def merge(arr, start, mid, end):
    temp = []
    left = start
    right = mid + 1
    
    while left <= mid and right <= end:
        if arr[left] < arr[right]:
            temp.append(arr[left])
            left += 1     
        else:
            temp.append(arr[right])
            right += 1
            
    while left <= mid:
        temp.append(arr[left])
        left += 1
        
    while right <= end:
        temp.append(arr[right])
        right += 1
        
    for i in range(len(temp)):
        arr[start + i] = temp[i]


array = [38, 27, 43, 3, 9, 82, 10, -1, 0]
print("Original array:", array)
merge_sort(array, 0, len(array)-1)
print("Sorted array:", array)
