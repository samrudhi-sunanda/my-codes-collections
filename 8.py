'''
8)Implement a real-time event processing system using a Circular Queue data structure
using array. The System should support the following features:
• Add an Event: When a new event occurs, it should be added to the event queue.
• Process the Next Event: The system should process and remove the event 
that has been in the queue the longest.
• Display Pending Events: Show all the events currently waiting to be processed.
• Cancel an Event: An event can be canceled if it has not been processed.
'''
size = 5
q = [None]*size
front = rear = -1

def add(e):
    global front, rear
    if (rear+1)%size == front:
        print("Full")
        return
    if front == -1: front = 0
    rear = (rear+1)%size
    q[rear] = e
    print(e, "added")

def process():
    global front, rear
    if front == -1:
        print("Empty")
        return
    print("Processing:", q[front])
    if front == rear: front = rear = -1
    else: front = (front+1)%size

def display():
    if front == -1:
        print("Empty")
        return
    i = front
    print("Events:", end=" ")
    while True:
        print(q[i], end=" ")
        if i == rear: break
        i = (i+1)%size
    print()

def cancel(e):
    global front, rear
    if front == -1:
        print("Empty")
        return
    items = []
    i = front
    while True:
        if q[i] != e: items.append(q[i])
        if i == rear: break
        i = (i+1)%size
    if e not in q:
        print(e, "not found")
        return
    for j in range(size): q[j] = None
    if not items: front = rear = -1
    else:
        front = 0; rear = len(items)-1
        for j in range(len(items)): q[j] = items[j]
    print(e, "canceled")

while True:
    ch = input("\n1.Add 2.Process 3.Display 4.Cancel 5.Exit: ")
    if ch=='1': add(input("Event: "))
    elif ch=='2': process()
    elif ch=='3': display()
    elif ch=='4': cancel(input("Event: "))
    elif ch=='5': break
