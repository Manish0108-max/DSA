"""
def find_duplicates(arr):
    seen=set()
    duplicates=set()
    for x in arr:
        if x in seen:
            duplicates.add(x)
        else:
            seen.add(x)
    return list(duplicates)
arr=list(map(int,input("Enter the element of the array:").split()))
print(find_duplicates(arr))
"""
def finddupli(arr):
    seen=set()
    duplicate=set()
    for i in arr:
        if i in seen:
           duplicate.add(i)
        else:
            seen.add(i)
    return list(duplicate)
arr=list(map(int,input("Elements:").split()))
print(finddupli(arr))
        