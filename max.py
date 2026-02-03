#Find the maximum elements in an array
def  find_max(arr):
    max_val=arr[0]
    for i in range(1,len(arr)):
        if arr[i]>max_val:
            max_val=arr[i]
    return max_val
arr=list(map(int,input("Elements: ").split()))
print(find_max(arr))