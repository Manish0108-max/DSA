#Remove duplicate from sorted array
def remove_duplicate(arr):
    if len(arr)==0:
        return 0
    k=1
    for i in range(1,len(arr)):
        if arr[i] !=arr[i-1]:
            arr[k]=arr[i]
            k +=1
    return k
arr=map(list(int,input("Eneter elements: ").split()))
print(remove_duplicate(arr))


