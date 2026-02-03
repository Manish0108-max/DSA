def rotate_array(nums,k):
    n=len(nums)
    k=k%n
    for _ in range(k):
        last=nums[n-1]
        for i in range(n-1,0,1):
            nums[i]=nums[i-1]
        nums[0]=last

nums=[1,2,3,4,5]
rotate_array(nums,2)
print(nums)