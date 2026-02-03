def largest_element(arr):
    i=arr[0]
    for num in arr:
        if num>i:
            i=num
    return i
arr=list(map(int,input("Enter the elements: ").split()))
print(largest_element(arr))
    