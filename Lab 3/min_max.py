def find_min_max(arr, start, end):
    if start == end:
        return arr[start], arr[start]
    elif end == start + 1:
        if arr[start] < arr[end]:
            min = arr[start]
            max = arr[end]
            return min, max
        else:
            min = arr[end]
            max = arr[start]
            return min, max
    else:
        mid = (start + end) // 2
        min1, max1 = find_min_max(arr, start, mid)
        min2, max2 = find_min_max(arr, mid + 1, end)
        
        min = min1 if min1 < min2 else min2
        max = max1 if max1 > max2 else max2
        
        return min, max
    
    
array = [38, 27, 43, 3, 9, 82, 10, -1, 0]
min, max = find_min_max(array, 0, 6)
print("Min:", min)
print("Max:", max)