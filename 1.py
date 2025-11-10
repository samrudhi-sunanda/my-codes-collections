#book name : how many times it borrow
books = {"book A" : 10,"book B":3,"book C":0}
m = [2,4,7,0,9,0]

#avg?
avg = sum(m)/len(m)
print("Average borrows:", avg)
max_b = max(books, key=books.get)
print("Max borrowed book:", max_b)
min_b = min(books,key=books.get)
print("Min borrowed book:", min_b)

#zero count
zero_count = m.count(0)
print("Number of books never borrowed:", zero_count)

#most borrowed book
most_borrowed = max(books, key=books.get)
print("Most borrowed book:", most_borrowed)

