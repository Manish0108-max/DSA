def move_to_end(arr):
    j=0
    for i in range(len(arr)):
        if arr[i]!=0:
            arr[j],arr[i]=arr[i], arr[j]
            j +=1
    return arr
arr=list(map(int,input("Elements: ").split()))
print(move_to_end(arr))