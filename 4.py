#selection sort
salaries=[4000.4,2000.56,1000.56,3000.43,5000.61]
def selectionsort(arr):
    n=len(arr)
    for i in range (n):
      mid_index=i
      for j in range(i+1,n):
         if arr[j]<arr[mid_index]:
           mid_index=j
        #swap
      arr[i],arr[mid_index]=arr[mid_index],arr[i]
    return arr  
print("original salaries:",salaries)
sel_sorted=selectionsort(salaries.copy())
print("list sorted using selection sort is ",sel_sorted)
#top 5
print("top 5 salaries ",sel_sorted[-5:][::-1])