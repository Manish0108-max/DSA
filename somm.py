arr=list(map(int,input("Enter the elements: ").split()))
min_val=arr[0]
max_val=arr[0]
for i in arr:
    if i<min_val:
        min_val=i
    if i>max_val:
        max_val=i
print("Sum of min and max:",min_val + max_val)