def second_largest(arr):
    if len(arr)<2:
        return "Not Possible"
    largest=arr[0]
    second=-10**18
    for num in arr:
        if num>largest:
            second=largest
            largest=num
        elif num != largest and num>second:
            second=num
    return second
arr=list(map(int,input("Elements: ").split()))
print(second_largest(arr))