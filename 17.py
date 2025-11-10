'''
17)In a computer system, multiple functions call one another during program execution. To 
manage these nested function calls efficiently, a Stack data structure is used to store the 
state of each function call. When a function is called, its details are pushed onto the 
stack, and when the function returns, its details are popped. Implement this mechanism 
using a Linked List, which allows dynamic allocation of memory and avoids stack 
overflow issues seen in static arrays. Demonstrate operations such as Push, Pop, and
Display, simulating how function call management is performed in real-time systems 
like compilers or interpreters.
'''
# Each node = [function_name, next_node]
top = None

def push(name):
    global top
    new_node = [name, None]
    if top:
        new_node[1] = top
    top = new_node
    print(f"Function '{name}' called (Pushed onto stack)")

def pop():
    global top
    if not top:
        print("Stack Underflow! No function to return from.")
        return
    print(f"Function '{top[0]}' returned (Popped from stack)")
    top = top[1]

def display():
    global top
    if not top:
        print("Call Stack is empty.")
        return
    temp = top
    print("\nCurrent Call Stack (Top to Bottom):")
    while temp:
        print("->", temp[0])
        temp = temp[1]

while True:
    print("\n1.Push (Call Function)  2.Pop (Return Function)  3.Display Stack  4.Exit")
    ch = input("Enter your choice: ")
    if ch == '1':
        name = input("Enter function name: ")
        push(name)
    elif ch == '2':
        pop()
    elif ch == '3':
        display()
    elif ch == '4':
        print("Program Ended.")
        break
    else:
        print("Invalid choice.")
