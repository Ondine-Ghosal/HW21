def max_difference(arr):
    min_value = arr[0]
    max_value = arr[0]
    
    for num in arr:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num
    
    return max_value - min_value

a = [4, 5, 234, 2, 6, 82, 234, 5234]
result = max_difference(a)
print("Output:", result)
