'''
#library management 
books={"book a":2,"book b":4,"book c":0}
m=[2,4,6,0,3,5]
avg=sum(m)/len(m)
print("average number of books borrowed by members is ",avg)
max_borrowed=max(books,key=books.get)
print("most borrowed book is ",max_borrowed)
min_borrowed=min(books,key=books.get)
print("least book borrowed is ",min_borrowed)
zero_c=m.count(0)
print("member with count zero borrowed is ",zero_c)
print("most borrowed book is ",max_borrowed)
'''
'''
#linearsearch
def linearsearch(key,arr):
    n=len(arr)
    for i in range(n):
        if arr[i]==key:
            return i
    return -1
arr=[10,20,30,40,50]
key=int(input("element to be searched is "))
index=linearsearch(key,arr)
if index==-1:
    print("element not found")
else:
    print("element get found at index ",index)
'''


'''
#binarysearch
def binarysearch(key,arr):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
           return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1  #not found
arr=[10,20,30,40,50]
key=int(input("elnter the key wann to be search "))
index=binarysearch(key,arr)
if index==-1:
    print("element not found")
else:
    print("elemnt found at index ",index)
'''
'''
doc = "" 
undo_stack = []
redo_stack = []

def make_changes():
    global doc, undo_stack, redo_stack
    new_text = input("Enter new text: ")
    undo_stack.append(doc)      # Save current state for undo
    redo_stack.clear()          # Clear redo stack after new change
    doc = new_text
    print("Changes applied successfully.")

def undo():
    global doc, undo_stack, redo_stack
    if undo_stack:
        redo_stack.append(doc)  # Save current state for redo
        doc = undo_stack.pop()  # Revert to previous state
        print("Undo done.")
    else:
        print("No action to undo.")

def redo():
    global doc, undo_stack, redo_stack
    if redo_stack:
        undo_stack.append(doc)  # Save current state for undo
        doc = redo_stack.pop()  # Restore last undone state
        print("Redo done.")
    else:
        print("No action to redo.")

def display():
    print("\nCurrent document text:")
    print(f"'{doc}'")
    print("-" * 40)

while True:
    print("\nText Editor Menu")
    print("1. Make Changes")
    print("2. Undo")
    print("3. Redo")
    print("4. Display")
    print("5. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        make_changes()
    elif choice == '2':
        undo()
    elif choice == '3':
        redo()
    elif choice == '4':
        display()
    elif choice == '5':
        print("Exiting program.")
        break
    else:
        print("Invalid choice.")
'''


'''
pizza
from collections import deque

# Graph representation (location: [connected locations])
graph = {
    'Shop': ['A', 'B'],
    'A': ['Shop', 'C', 'D'],
    'B': ['Shop', 'E'],
    'C': ['A'],
    'D': ['A', 'E'],
    'E': ['B', 'D']
}
# Each edge has same travel time (for simplicity)
travel_time = 5  # minutes between any two connected locations

def deliver_pizzas(graph, start):
    visited = set()
    queue = deque([(start, 0)])  # (location, total_time)
    delivery_order = []
    total_time = 0

    while queue:
        location, time = queue.popleft()

        if location not in visited:
            visited.add(location)
            delivery_order.append((location, time))
            total_time = max(total_time, time)

            # Add all connected locations
            for neighbor in graph[location]:
                if neighbor not in visited:
                    queue.append((neighbor, time + travel_time))

    return delivery_order, total_time


# Run from shop
order, total_time = deliver_pizzas(graph, 'Shop')

# Display results
print("Pizza Delivery Order and Time:")
for loc, t in order:
    print(f"{loc} - delivered in {t} minutes")

print(f"\nTotal Time to Deliver to All Locations: {total_time} minutes")

'''


'''
#13,14)insert search delete display in hash table
SIZE = 10
table = [None] * SIZE
def insert():
    k = int(input("enter a key to be inserted: "))
    i = k %SIZE
    while table[i] is not None and table[i] != "DEL":
        i = (i+1) %SIZE
    table [i] = k
    print("inserted key: ",i)
def search():
    k = int(input("Enter a key to be searched:"))
    i = k %SIZE
    for _ in range(SIZE):
        if table[i] == k:
            print("found at index: ",i)
            return
        i = (i+1) %SIZE
    print("Not Found.")
def delete():
    k = int(input("enter the key to be delete:"))
    i = k % SIZE
    for _ in range(SIZE):
        if table[i] == k:
            table[i] = "DEL"
            print("key deleted at index: ",i)
            return
        i = (i+1) % SIZE
    print("key not found.")
def display():
    for i in range(SIZE):
        print( i ,":",table[i])

while True:
    print("1.INSERT")
    print("2.SEARCH")
    print("3.DELETE")
    print("4.DISPLAY")
    print("5.EXIT")
    ch = input("enter your choice: ")

    if ch == '1':insert()
    elif ch == '2':search()
    elif ch == '3':delete()
    elif ch =='4':display()
    elif ch == '5':break
    else:print("INVALID CHOICE")
'''