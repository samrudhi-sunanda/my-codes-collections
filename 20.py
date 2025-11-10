'''
20)Implement a real-time event processing system using a Circular Queue data structure
using linked list. The System should support the following features:
• Add an Event: When a new event occurs, it should be added to the event queue.
• Process the Next Event: The system should process and remove the event 
that has been in the queue the longest.
• Display Pending Events: Show all the events currently waiting to be processed.
• Cancel an Event: An event can be canceled if it has not been processed.
'''
front = None
rear = None

def add_event(name):
    global front, rear
    new = [name, None]
    if front is None:
        front = rear = new
        rear[1] = front
    else:
        rear[1] = new
        rear = new
        rear[1] = front
    print(name, "added.")

def process_event():
    global front, rear
    if front is None:
        print("No events to process.")
        return
    print("Processing:", front[0])
    if front == rear:
        front = rear = None
    else:
        front = front[1]
        rear[1] = front

def display():
    global front
    if front is None:
        print("No pending events.")
        return
    print("\nPending Events:")
    temp = front
    while True:
        print("->", temp[0])
        temp = temp[1]
        if temp == front:
            break

def cancel(name):
    global front, rear
    if front is None:
        print("No events to cancel.")
        return
    temp = front
    prev = rear
    while True:
        if temp[0] == name:
            print(name, "canceled.")
            if temp == front:
                process_event()
                return
            elif temp == rear:
                rear = prev
                rear[1] = front
            else:
                prev[1] = temp[1]
            return
        prev = temp
        temp = temp[1]
        if temp == front:
            break
    print(name, "not found.")

while True:
    print("\n1.Add  2.Process  3.Display  4.Cancel  5.Exit")
    ch = input("Choice: ")
    if ch == '1':
        add_event(input("Enter event name: "))
    elif ch == '2':
        process_event()
    elif ch == '3':
        display()
    elif ch == '4':
        cancel(input("Enter event name to cancel: "))
    elif ch == '5':
        break
    else:
        print("Invalid choice.")
