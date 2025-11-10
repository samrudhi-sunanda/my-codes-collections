'''
18)Consider a real-time scenario where customers arrive at a ticket booking counter one 
after another. The customers must be served in the same order they arrive — the First 
In First Out (FIFO) manner. Design a Queue using a Linked List to handle this 
system dynamically. Each node in the linked list represents a customer waiting in line. 
Implement operations such as Enqueue (customer joins the queue), Dequeue (customer 
is served and leaves), and Display (show waiting customers). This practical simulates 
real-time service queue management systems used in banks, hospitals, or ticketing 
applications.
'''
front = None
rear = None

def enqueue(name):
    global front, rear
    new_node = [name, None]
    if rear is None:   # if queue empty
        front = rear = new_node
    else:
        rear[1] = new_node
        rear = new_node
    print(f"{name} joined the queue.")

def dequeue():
    global front, rear
    if front is None:
        print("Queue is empty. No customer to serve.")
        return
    print(f"{front[0]} was served and left the queue.")
    front = front[1]
    if front is None:  # if queue becomes empty
        rear = None

def display():
    global front
    if front is None:
        print("No customers in the queue.")
        return
    temp = front
    print("\nCurrent Queue (Front to Rear):")
    while temp:
        print("->", temp[0])
        temp = temp[1]

while True:
    print("\n1.Enqueue (New Customer)  2.Dequeue (Serve Customer)  3.Display Queue  4.Exit")
    ch = input("Enter your choice: ")
    if ch == '1':
        name = input("Enter customer name: ")
        enqueue(name)
    elif ch == '2':
        dequeue()
    elif ch == '3':
        display()
    elif ch == '4':
        print("Program Ended.")
        break
    else:
        print("Invalid choice.")
