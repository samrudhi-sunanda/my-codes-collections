#linear search code
def linearsearch(key,arr):
    n=len(arr)
    for i in range(n):
        if arr[i]==key:
            return i
    return -1
    
arr=[1,3,5,7,9,0,11]
key=int(input("key that want to be searched is :"))
index=linearsearch(key,arr)

if index==-1:
    print("element not found")
else:
    print("element found at index",index)

    