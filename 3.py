#binarysearch code
def binarysearch(key,arr):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid   #found
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1   #not found
arr=[1,2,3,4,6,90,11]
key=int(input("element to be searched "))
index=binarysearch(key,arr)

if index==-1:
    print("element not found")
else:
    print("element found at index: ",index)
 