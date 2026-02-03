"""
def array_sum(arr):
    total=0
    for num in arr:
        total +=num
    return total
arr=list(map(int,input("Enter the elements:").split()))
print(array_sum(arr))
"""
def sum_array(arr):
    total=0
    for i in range(len(arr)):
        total +=arr[i]
    return total
arr=list(map(int,input("Enter the elements: ").split()))
print(sum_array(arr))