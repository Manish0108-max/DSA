def lrbo(arr):
    if len(arr)==0:
        return arr
    first=arr[0]
    for i in range(len(arr)-1):
        arr[i]=arr[i+1]
    arr[-1]=first
    return arr
arr=list(map(int,input("Elements: ").split()))
print(lrbo(arr))