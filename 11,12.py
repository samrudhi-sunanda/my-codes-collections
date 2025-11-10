'''
11,12)Implement a hash table of size 10 and use the division method as a hash function. In case
of a collision, use chaining. Implement the following operations:
• Insert(key): Insert key-value pairs into the hash table.
• Search(key): Search for the value associated with a given key.
• Display(): Displays the hash table.
• Delete(key): Deletes the key-value pair associated with a given key.
'''

# Hash Table using Division Method and Chaining
SIZE = 10
table = [[] for _ in range(SIZE)]

def insert():
    k = int(input("Enter key: "))
    v = input("Enter value: ")
    i = k % SIZE
    for p in table[i]:
        if p[0] == k:
            p[1] = v
            print("Value updated!")
            return
    table[i].append([k, v])
    print(f"Inserted ({k}, {v}) at index {i}")

def search():
    k = int(input("Enter key to search: "))
    i = k % SIZE
    for p in table[i]:
        if p[0] == k:
            print(f"Found at index {i}: {p[0]} -> {p[1]}")
            return
    print("Key not found")

def delete():
    k = int(input("Enter key to delete: "))
    i = k % SIZE
    for p in table[i]:
        if p[0] == k:
            table[i].remove(p)
            print(f"Deleted key {k} from index {i}")
            return
    print("Key not found")

def display():
    print("\nHash Table:")
    for i in range(SIZE):
        print(f"{i} : {table[i]}")

# Main Menu
while True:
    print("\n1.Insert 2.Search 3.Delete 4.Display 5.Exit")
    ch = input("Choice: ")

    if ch == '1':
        insert()
    elif ch == '2':
        search()
    elif ch == '3':
        delete()
    elif ch == '4':
        display()
    elif ch == '5':
        break
    else:
        print("Invalid choice!")

