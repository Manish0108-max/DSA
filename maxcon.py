def max_con(arr):
    current=0
    maximum=0
    for i in arr:
        if i==1:
            currrent +=1
            if current >maximum:
                maximum=current
        else:
            current=0
    return maximum
arr=[1,2,1,0,1,1,1,2]
print(max_con(arr))