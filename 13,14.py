'''
13,14)
Design and implement a hash table of fixed size. Use the division method for the hash
function and resolve collisions using linear probing. Allow the user to perform the 
following operations:
 • Insert a key
 • Search for a key
 • Display the table
 • Delete a key
'''
# Simple Hash Table (Division Method + Linear Probing)
SIZE = 10
table = [None] * SIZE

def insert():
    k = int(input("Enter key: "))
    i = k % SIZE
    while table[i] is not None and table[i] != "DEL":
        i = (i + 1) % SIZE
    table[i] = k
    print("Inserted at index", i)

def search():
    k = int(input("Enter key to search: "))
    i = k % SIZE
    for _ in range(SIZE):
        if table[i] == k:
            print("Found at index", i)
            return
        i = (i + 1) % SIZE
    print("Not found")

def delete():
    k = int(input("Enter key to delete: "))
    i = k % SIZE
    for _ in range(SIZE):
        if table[i] == k:
            table[i] = "DEL"
            print("Deleted from index", i)
            return
        i = (i + 1) % SIZE
    print("Not found")

def display():
    for i in range(SIZE):
        print(i, ":", table[i])

while True:
    print("\n1.Insert 2.Search 3.Delete 4.Display 5.Exit")
    ch = input("Choice: ")
    if ch == '1': insert()
    elif ch == '2': search()
    elif ch == '3': delete()
    elif ch == '4': display()
    elif ch == '5': break
    else: print("Invalid")

        