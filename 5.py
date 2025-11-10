#bubble sort
salaries=[4000.4,2000.56,1000.56,3000.43,5000.61]
def bubblesort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                #swap
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
print("original salaries: ",salaries)
bub_sorted=bubblesort(salaries.copy())
print("sorted using bubble sort:",bub_sorted)
print("top 5 salaries:",bub_sorted[-5:][::-1])